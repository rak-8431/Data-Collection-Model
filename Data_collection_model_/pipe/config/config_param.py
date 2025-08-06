# config/config_training.py

training_config = {
    "train_texts_file": "artifact/output/merged_text_file.txt",
    "val_texts_file": None,  # Or provide a validation file path if available
    "model_save_dir": "artifact/model_saved",
    "load_dir":"artifact/model_saved",
    "batch_size": 64,
    "epochs": 16,
    "patience": 3,
    "artifact_dir":"artifact",
    "learning_rate":5e-5,
    "weight_decay":0.01,
}