from config.conf_path import text_processing_config
from config.config_param import training_config
import logging
from _preprocess.text_preprocessing import PreprocessingPipeline
from model_training.train_model import  ModelTraining
from utils.common_utils import setup_logging
from pathlib import Path



def main():
    """
    Intent:
    This script orchestrates the end-to-end NLP pipeline:
    1. Preprocessing raw PDFs or markdown files into a cleaned, merged text file.
    2. Training a machine learning model on the preprocessed text.
    It sets up logging, runs the preprocessing pipeline, then runs the training,
    and logs success or any errors encountered.
    """
    # Setup logging first
    setup_logging(Path(text_processing_config["log_file"]))
    logging.info(" Starting main pipeline")

    try:
        # Step 1: Preprocess raw PDFs or markdown to clean merged text file
        preprocessing = PreprocessingPipeline(
            input_dir=Path(text_processing_config["input_dir"]),
            output_md_dir=Path(text_processing_config["output_md_dir"]),
            output_text_dir=Path(text_processing_config["output_text_dir"]),
            merged_text_file=Path(text_processing_config["merged_text_file"]),
            log_file=Path(text_processing_config["log_file"])
        )
        preprocessing.run()

        # Step 2: Train the model on the cleaned merged text file
        ModelTraining.run(
            train_texts_file=training_config["train_texts_file"],
            val_texts_file=training_config.get("val_texts_file", None),
            model_save_dir=training_config["model_save_dir"],
            batch_size=training_config["batch_size"],
            epochs=training_config["epochs"],
            patience=training_config["patience"],
            artifact_dir=training_config["artifact_dir"],
            learning_rate=training_config["learning_rate"],
            weight_decay=training_config["weight_decay"]
        )

        logging.info(" Pipeline completed successfully!")

    except Exception as e:
        logging.exception(f" Pipeline failed: {e}")

if __name__ == "__main__":
    main()