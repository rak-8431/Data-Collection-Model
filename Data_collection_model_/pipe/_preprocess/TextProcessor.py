import os
import chardet
import re
from pipe.utils.common_utils import read_file
from pipe.config.conf_path import *
class TextProcessor:
    def __init__(self, input_folder: str, output_file: str):
        self.input_folder = input_folder
        self.output_file = output_file

    def extract_encoding(self, file_path: str) -> str:
        with open(file_path, 'rb') as f:
            encoding = chardet.detect(f.read())
        return encoding['encoding']

    def split_into_sentences(self, text: str) -> list:
        raw_sentences = re.split(r'(?<=[.?!])\s+', text)
        cleaned_sentences = []
        for sentence in raw_sentences:
            sentence=sentence.strip()
            
            #keep only sentence with8 or more words
            if len(sentence.strip())>=8:
                cleaned_sentences.append(sentence)

        return cleaned_sentences

    # def merge_and_clean(self):
    #     processed = 0
    #     all_docs = []

    #     for filename in os.listdir(self.input_folder):
    #         if filename.lower().endswith('.txt'):
    #             file_path = os.path.join(self.input_folder, filename)
    #             try:
    #                 print(f"{processed}. Processing: {filename}")
    #                 raw_text = read_file(file_path)
    #                 all_docs.extend(self.split_into_sentences(raw_text))
    #                 processed += 1
    #             except Exception as e:
    #                 print(f"Error processing {filename}: {e}")

    #     final_txt = list(set(all_docs))
    #     with open(self.output_file, 'w', encoding='utf-8') as f:
    #         f.write('\n'.join(final_txt))

    #     print(f"Merged and cleaned {processed} file(s) into {self.output_file}")
    #     return final_txt

    def merge_and_clean(self, files_to_merge=None):
        processed = 0
        all_docs = []

        # If no specific files are passed, process all
        target_files = files_to_merge if files_to_merge else [
            os.path.join(self.input_folder, f)
            for f in os.listdir(self.input_folder)
            if f.lower().endswith('.txt')
        ]

        for file_path in target_files:
            try:
                print(f"{processed}. Processing: {os.path.basename(file_path)}")
                raw_text = read_file(file_path)
                all_docs.extend(self.split_into_sentences(raw_text))
                processed += 1
            except Exception as e:
                print(f"Error processing {os.path.basename(file_path)}: {e}")

        # Remove duplicates
        final_txt = list(set(all_docs))

        # ✅ Append if merged file exists and we are adding new files
        if os.path.exists(self.output_file) and files_to_merge:
            with open(self.output_file, 'a', encoding='utf-8') as f:
                for sentence in final_txt:
                    f.write(sentence + '\n')
        else:
            with open(self.output_file, 'w', encoding='utf-8') as f:
                f.write('\n'.join(final_txt))

        print(f"Merged and cleaned {processed} new file(s) into {self.output_file}")
        return final_txt
    
    @staticmethod
    def run(input,output):
        processor=TextProcessor(input,output)
        clened_sentence=processor.merge_and_clean()
        return clened_sentence
    
if __name__=='__main__':
    TextProcessor.run(
        input=text_processing_config["output_text_dir"],
        output=text_processing_config["merged_text_file"]
    )