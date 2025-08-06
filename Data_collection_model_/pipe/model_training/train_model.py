# training/train_model.py

import os
import torch
from tqdm import tqdm
from pathlib import Path
from torch.utils.data import DataLoader
from torch.optim import AdamW
from transformers import RobertaForMaskedLM, RobertaTokenizerFast, get_scheduler
from sklearn.model_selection import train_test_split
from pipe.model_training.dataset import OpticalDataset
import matplotlib.pyplot as plt
from pipe.config.config_param import training_config
from pipe.config.conf_path import text_processing_config
import logging
from pipe.utils.common_utils import setup_logging
log_p=Path(text_processing_config["log_file"])
setup_logging(log_p)
logger=logging.getLogger(__name__)
class ModelTraining:
    """
train_model.py

Intent:
This module trains a RoBERTa-based Masked Language Model (MLM) using HuggingFace Transformers.
It includes data preparation (tokenization + masking), training with optional validation, 
early stopping, checkpoint saving, and loss visualization. 

Key Steps:
- Tokenize input text and apply random masking (MLM objective).
- Train using RobertaForMaskedLM.
- Evaluate on a validation set (if provided).
- Save the best model and training artifacts (e.g., loss plots, checkpoints).

This script can be executed directly or imported as a module in a larger pipeline.
"""

    @staticmethod
    def prepare_data(texts, tokenizer):
        logger.info("Preparing data")
        inputs = tokenizer(texts, return_tensors='pt', max_length=512, truncation=True, padding='max_length')
        inputs['labels'] = inputs.input_ids.detach().clone()

        rand = torch.rand(inputs.input_ids.shape)
        mask_arr = (rand < 0.15) * (inputs.input_ids != tokenizer.cls_token_id) * \
                   (inputs.input_ids != tokenizer.sep_token_id) * (inputs.input_ids != tokenizer.pad_token_id)

        for i in range(inputs.input_ids.shape[0]):
            selection = torch.flatten(mask_arr[i].nonzero()).tolist()
            inputs.input_ids[i, selection] = tokenizer.mask_token_id

        return OpticalDataset(inputs)

    @staticmethod
    def initialize_model(model_name):
        logger.info("Initializing model")
        tokenizer = RobertaTokenizerFast.from_pretrained(model_name)
        model = RobertaForMaskedLM.from_pretrained(model_name)
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        model.to(device)
        return model, tokenizer, device

    @staticmethod
    def save_checkpoint(model, optimizer, epoch, loss, path):
        logger.info("saving checkpoint")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        torch.save({
            'model_state_dict': model.state_dict(),
            'optimizer_state_dict': optimizer.state_dict(),
            'epoch': epoch,
            'loss': loss
        }, path)
        print(f" Checkpoint saved to {path}")
        logger.info("checkpoint saved")

    @staticmethod
    def train(model, tokenizer, train_dataset, val_dataset, batch_size, epochs, patience,artifact_dir,learning_rate,weight_decay):
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        val_loader = DataLoader(val_dataset, batch_size=batch_size) if val_dataset else None

        optimizer = AdamW(model.parameters(), lr=learning_rate,weight_decay=weight_decay)
        scheduler = get_scheduler("linear", optimizer=optimizer, num_warmup_steps=0, num_training_steps=len(train_loader) * epochs)
        device = next(model.parameters()).device

        best_val_loss = float("inf")
        no_improvement = 0
        train_losses, val_losses = [], []

        for epoch in range(epochs):
            model.train()
            total_train_loss = 0
            for batch in tqdm(train_loader, desc=f"Epoch {epoch}"):
                optimizer.zero_grad()
                input_ids, attention_mask, labels = batch['input_ids'].to(device), batch['attention_mask'].to(device), batch['labels'].to(device)
                loss = model(input_ids, attention_mask=attention_mask, labels=labels).loss
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                optimizer.step()
                scheduler.step()
                total_train_loss += loss.item()

            avg_train_loss = total_train_loss / len(train_loader)
            train_losses.append(avg_train_loss)

            if val_loader:
                model.eval()
                total_val_loss = 0
                with torch.no_grad():
                    for batch in val_loader:
                        inputs = {k: v.to(device) for k, v in batch.items()}
                        total_val_loss += model(**inputs).loss.item()
                avg_val_loss = total_val_loss / len(val_loader)
                val_losses.append(avg_val_loss)

                if avg_val_loss < best_val_loss:
                    best_val_loss = avg_val_loss
                    no_improvement = 0
                    checkp=os.path.join(artifact_dir,"checkpt")
                    os.makedirs(checkp,exist_ok=True)
                    checkpoint_path=os.path.join(checkp,f"best_model_epoch{epoch}.pt")
                    ModelTraining.save_checkpoint(model, optimizer, epoch, avg_val_loss,checkpoint_path)
                else:
                    no_improvement += 1
                    if no_improvement >= patience:
                        print(" Early stopping")
                        break

                print(f"Epoch {epoch} - Train Loss: {avg_train_loss:.4f}, Val Loss: {avg_val_loss:.4f}")
            else:
                print(f"Epoch {epoch} - Train Loss: {avg_train_loss:.4f}")

        ModelTraining.plot_loss(train_losses, val_losses,artifact_dir)

    @staticmethod
    def plot_loss(train_losses, val_losses,artifact_dir):
        plt.figure(figsize=(10, 6))
        plt.plot(train_losses, label='Training Loss', marker='o')
        if val_losses:
            plt.plot(val_losses, label='Validation Loss', marker='x')
        plt.xlabel("Epoch")
        plt.ylabel("Loss")
        plt.title("Training and Validation Loss Over Epochs")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        os.makedirs(artifact_dir,exist_ok=True)
        loss_=os.path.join(artifact_dir,"checkpt")
        loss_plot_path=os.path.join(loss_,"loss_plot.png")
        plt.savefig(loss_plot_path)
        plt.show()

    @staticmethod
    def save_model(model, tokenizer, path):
        os.makedirs(path, exist_ok=True)
        model.save_pretrained(path)
        tokenizer.save_pretrained(path)
        print(f" Model saved to {path}")
        logger.info("model saved")

    @staticmethod
    def run(train_texts_file, val_texts_file, model_save_dir, batch_size, epochs, patience,artifact_dir,learning_rate,weight_decay):
        # Load training and validation texts
        with open(train_texts_file, 'r', encoding='utf-8') as f:
            train_texts = f.read().splitlines()

        if val_texts_file:
            with open(val_texts_file, 'r', encoding='utf-8') as f:
                val_texts = f.read().splitlines()
        else:
            train_texts, val_texts = train_test_split(train_texts, test_size=0.2, random_state=42)
        model_name=training_config["load_dir"] if training_config["load_dir"] else "roberta-base"
        model, tokenizer, device = ModelTraining.initialize_model(model_name)
        train_dataset = ModelTraining.prepare_data(train_texts, tokenizer)
        val_dataset = ModelTraining.prepare_data(val_texts, tokenizer)

        ModelTraining.train(model, tokenizer, train_dataset, val_dataset, batch_size, epochs, patience,artifact_dir,learning_rate,weight_decay)
        ModelTraining.save_model(model, tokenizer, model_save_dir)
        print(f" Model training complete and saved to {model_save_dir}")
        logging.info("model training completed")


if __name__ == "__main__":
    ModelTraining.run(
        train_texts_file=training_config["train_texts_file"],
        val_texts_file=training_config["val_texts_file"],
        model_save_dir=training_config["model_save_dir"],
        batch_size=training_config["batch_size"],
        epochs=training_config["epochs"],
        patience=training_config["patience"],
        artifact_dir=training_config["artifact_dir"],
        learning_rate=training_config["learning_rate"],
        weight_decay=training_config["weight_decay"]
    )