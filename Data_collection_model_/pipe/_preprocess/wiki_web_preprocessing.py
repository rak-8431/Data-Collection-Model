# from pathlib import Path
# from pipe.utils.common_utils import md_to_text,clean_text,split_into_sentences

# class MarkdownToTextConverter:
#     def convert_md_to_txt(self, md_file: Path, txt_file: Path):
#         if not md_file.exists():
#             print(f"File does not exist: {md_file}")
#             return

#         try:
#             with md_file.open('r', encoding='utf-8') as f:
#                 md_content = f.read()
#         except Exception as e:
#             print(f"Error reading file {md_file}: {e}")
#             return

#         text = md_to_text(md_content)
#         cleaned = clean_text(text)
#         sentences = split_into_sentences(cleaned)

#         try:
#             with txt_file.open('w', encoding='utf-8') as f:
#                 for sentence in sentences:
#                     f.write(sentence + "\n")
#         except Exception as e:
#             print(f"Error writing to {txt_file}: {e}")
#             return

#         print(f"Converted {md_file.name} to {txt_file.name}")

#     def convert_md_folder_to_txt_folder(self, input_folder: Path, output_folder: Path):
#         output_folder.mkdir(parents=True, exist_ok=True)
#         for md_file in input_folder.glob("*.md"):
#             txt_file = output_folder / (md_file.stem + ".txt")
#             self.convert_md_to_txt(md_file, txt_file)

from pathlib import Path
from pipe.utils.common_utils import md_to_text, clean_text, split_into_sentences

class MarkdownToTextConverter:
    def convert_md_to_txt(self, md_file: Path, txt_file: Path):
        # Skip conversion if txt file already exists
        if txt_file.exists():
            print(f"Skipping (already converted): {md_file.name}")
            return

        if not md_file.exists():
            print(f"File does not exist: {md_file}")
            return

        try:
            with md_file.open('r', encoding='utf-8') as f:
                md_content = f.read()
        except Exception as e:
            print(f"Error reading file {md_file}: {e}")
            return

        text = md_to_text(md_content)
        cleaned = clean_text(text)
        sentences = split_into_sentences(cleaned)

        try:
            with txt_file.open('w', encoding='utf-8') as f:
                for sentence in sentences:
                    f.write(sentence + "\n")
        except Exception as e:
            print(f"Error writing to {txt_file}: {e}")
            return

        print(f"Converted {md_file.name} to {txt_file.name}")

    def convert_md_folder_to_txt_folder(self, input_folder: Path, output_folder: Path):
        output_folder.mkdir(parents=True, exist_ok=True)
        for md_file in input_folder.glob("*.md"):
            txt_file = output_folder / (md_file.stem + ".txt")

            # Skip if txt file already exists
            if txt_file.exists():
                print(f"Skipping (already processed): {md_file.name}")
                continue

            self.convert_md_to_txt(md_file, txt_file)
