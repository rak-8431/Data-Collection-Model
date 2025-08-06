# import logging
# from pathlib import Path
# from pipe._preprocess.txt_book_preprocessing import PDFtoTextConverter
# from pipe._preprocess.wiki_web_preprocessing import MarkdownToTextConverter
# from pipe._preprocess.TextProcessor import TextProcessor
# from pipe.config.conf_path import *
# from pipe.utils.common_utils import *
# class PreprocessingPipeline:
#     def __init__(self, input_dir, output_md_dir, output_text_dir, merged_text_file, log_file):
#         self.input_dir = input_dir
#         self.output_md_dir = output_md_dir
#         self.output_text_dir = output_text_dir
#         self.merged_text_file = merged_text_file
#         self.log_file = log_file

#         self._logger=logging.getLogger(__name__)


#     def run(self):
#         try:
#             pdf_files = list(self.input_dir.glob("*.pdf"))
#             md_files_input = list(self.input_dir.glob("*.md"))

#             if pdf_files:
#                 logging.info("PDF files found. Starting PDF → MD → TXT conversion.")
#                 pdf_converter = PDFtoTextConverter(pdf_file_path="")  # dummy init
#                 pdf_converter.process_pdf_folder(
#                     input_folder=str(self.input_dir),
#                     output_md_folder=str(self.output_md_dir),
#                     output_txt_folder=str(self.output_text_dir)
#                 )

#             if md_files_input:  # changed from elif to if
#                 logging.info("Markdown files found. Converting to TXT.")
#                 md_converter = MarkdownToTextConverter()
#                 md_converter.convert_md_folder_to_txt_folder(
#                     input_folder=self.input_dir,
#                     output_folder=self.output_text_dir
#                 )

#             if not pdf_files and not md_files_input:
#                 logging.warning("No PDF or Markdown files found. Exiting.")
#                 return


#             txt_files = list(self.output_text_dir.glob("*.txt"))
#             if not txt_files:
#                 logging.error("No text files found for training.")
#                 return

#             logging.info("Merging and cleaning .txt files...")
#             processor = TextProcessor(str(self.output_text_dir),str(self.merged_text_file))
#             cleaned_sentences = processor.merge_and_clean()

#             if not cleaned_sentences:
#                 logging.error(" No valid sentences after cleaning. Aborting.")
#                 return

#             logging.info(f"Preprocessing complete. Merged file at {self.merged_text_file}")

#         except Exception as e:
#             logging.exception(f"Preprocessing failed: {e}")


# if __name__ == "__main__":
#     # Replace with your actual paths
#     preprocess = PreprocessingPipeline(

#     input_dir = text_processing_config["input_dir"],
#     output_md_dir = text_processing_config["output_md_dir"],
#     output_text_dir = text_processing_config["output_text_dir"],
#     merged_text_file = text_processing_config["merged_text_file"],
#     log_file = text_processing_config["log_file"],
#     model_dir = text_processing_config["model_dir"]
#     )
#     preprocess.run()

import logging
from pathlib import Path

class PreprocessingPipeline:
    def __init__(self, input_dir, output_md_dir, output_text_dir, merged_text_file, log_file):
        self.input_dir = Path(input_dir)
        self.output_md_dir = Path(output_md_dir)
        self.output_text_dir = Path(output_text_dir)
        self.merged_text_file = Path(merged_text_file)
        self.log_file = log_file
        self.processed_log = self.output_text_dir / "processed_files.log"  # Track processed files

    def _load_processed_files(self):
        if self.processed_log.exists():
            with open(self.processed_log, "r", encoding="utf-8") as f:
                return set(f.read().splitlines())
        return set()

    def _update_processed_files(self, new_files):
        with open(self.processed_log, "a", encoding="utf-8") as f:
            for file in new_files:
                f.write(file + "\n")

    def run(self):
        try:
            pdf_files = list(self.input_dir.glob("*.pdf"))
            md_files = list(self.input_dir.glob("*.md"))

            if pdf_files:
                logging.info("Converting PDFs to text...")
                from pipe._preprocess.txt_book_preprocessing import PDFtoTextConverter
                converter = PDFtoTextConverter(pdf_file_path="")
                converter.process_pdf_folder(str(self.input_dir), str(self.output_md_dir), str(self.output_text_dir))

            if md_files:
                logging.info("Converting Markdown to text...")
                from pipe._preprocess.wiki_web_preprocessing import MarkdownToTextConverter
                md_converter = MarkdownToTextConverter()
                md_converter.convert_md_folder_to_txt_folder(self.input_dir, self.output_text_dir)

            txt_files = list(self.output_text_dir.glob("*.txt"))
            if not txt_files:
                logging.warning("No text files found for merging.")
                return

            # Load already processed files
            processed_files = self._load_processed_files()
            new_files = [f for f in txt_files if f.name not in processed_files]

            if not new_files:
                logging.info("No new files to process. Skipping merge.")
                return

            logging.info(f"Merging {len(new_files)} new files...")
            from pipe._preprocess.TextProcessor import TextProcessor
            processor = TextProcessor(str(self.output_text_dir), str(self.merged_text_file))
            cleaned_sentences = processor.merge_and_clean(files_to_merge=new_files)

            # Append new content to merged file
            with open(self.merged_text_file, "a", encoding="utf-8") as merged:
                for sentence in cleaned_sentences:
                    merged.write(sentence + "\n")

            # Update log
            self._update_processed_files([f.name for f in new_files])
            logging.info(f"Updated merged file at {self.merged_text_file}")

        except Exception as e:
            logging.exception(f"Preprocessing failed: {e}")
