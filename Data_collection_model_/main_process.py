import sys
from pathlib import Path
from Data_collection_pipeline.main import main_pipeline as main
from pipe.model_training.train_model import ModelTraining
from pipe._preprocess.text_preprocessing import PreprocessingPipeline
from Data_collection_pipeline.config.key import API_KEYS
from pipe.config.conf_path import text_processing_config
from Data_collection_pipeline.config.path import web_articles_folder, wikipedia_dir, papers_dir
from pipe.utils.data_consolidator import move_pdf_md_files_to_preprocessing_input
from pipe.config.config_param import training_config

def run_full_pipeline():
    # Input Queries
    input_queries = ["Optical Power Budget & Link Budget Calculations in Layer-1 in OSI Model"]
    # Select APIs to use
    apis_to_use = ["SerpAPI"]  # Or take user input if needed
    num_results = 30# Adjust as needed

    #  Step 1: Collect data
    main(input_queries, API_KEYS, apis_to_use=apis_to_use, num_results=num_results)

    # Step 2: Move collected PDF and MD files into training input
    move_pdf_md_files_to_preprocessing_input(
        source_dirs=[papers_dir, web_articles_folder, wikipedia_dir],
        target_dir=text_processing_config["input_dir"] #artifact/raw_data
    )

    # Step 3: Preprocess text files
    preprocess = PreprocessingPipeline(
        input_dir=Path(text_processing_config["input_dir"]),
        output_md_dir=Path(text_processing_config["output_md_dir"]),
        output_text_dir=Path(text_processing_config["output_text_dir"]),
        merged_text_file=Path(text_processing_config["merged_text_file"]),
        log_file=Path(text_processing_config["log_file"])
    )
    preprocess.run()

    # # Step 4: Train model
    # ModelTraining.run(
    #     train_texts_file=training_config["train_texts_file"],
    #     val_texts_file=training_config.get("val_texts_file", None),
    #     model_save_dir=training_config["model_save_dir"],
    #     batch_size=training_config["batch_size"],
    #     epochs=training_config["epochs"],
    #     patience=training_config["patience"],
    #     artifact_dir=training_config["artifact_dir"],
    #     learning_rate=training_config["learning_rate"],
    #     weight_decay=training_config["weight_decay"]
    # )

if __name__ == "__main__":
    run_full_pipeline()
