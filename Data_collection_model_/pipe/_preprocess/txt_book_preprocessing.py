import logging
import re
from pathlib import Path
from typing import Optional, Tuple, Dict
from tqdm import tqdm
import pymupdf4llm

from pipe.utils.common_utils import md_to_text,clean_text,is_english,split_into_sentences
class PDFtoTextConverter:
    def __init__(self, pdf_file_path: str):
        self.pdf_file_absolute_path = Path(pdf_file_path).resolve()
        self.logger = logging.getLogger(__name__)

    def _improve_markdown_content(self, content: str) -> str:
        content = re.sub(r'^##\s+(.+)$', r'# \1', content, flags=re.MULTILINE)
        content = re.sub(r'^###\s+(.+)$', r'## \1', content, flags=re.MULTILINE)
        return content

    def remove_references_section(self, text: str) -> str:
        lines = text.splitlines()
        section_header_pattern = re.compile(r'^\s*[#\*\s]*\b(references?|acknowledg(e)?ments?|bibliography|index)\b[:\.\s#\*]*$', re.IGNORECASE)
        numbered_item_pattern = re.compile(r'^\s*(\d+\.|\[\d+\])\s+')
        candidate_indices = []

        for i, line in enumerate(lines):
            if section_header_pattern.match(line.strip()):
                j = i + 1
                while j < len(lines):
                    if numbered_item_pattern.match(lines[j]):
                        candidate_indices.append(i)
                        break
                    elif lines[j].strip():
                        break
                    j += 1

        if candidate_indices:
            return '\n'.join(lines[:candidate_indices[-1]]).strip()
        return text

    def create_md_file(self, output_md: Path) -> Tuple[Optional[Dict], Path]:
        try:
            md_response = pymupdf4llm.to_markdown(str(self.pdf_file_absolute_path), page_chunks=True)
            with output_md.open('w', encoding='utf-8') as f:
                for page in tqdm(md_response, desc=f"Converting {self.pdf_file_absolute_path.name}", unit="page"):
                    improved_content = self._improve_markdown_content(page['text'])
                    f.write(improved_content or page['text'])
            return md_response, output_md
        except Exception as e:
            self.logger.error(f"Failed to generate MD file {output_md}: {str(e)}", exc_info=True)
            return None, output_md

    def create_txt_file(self, output_txt: Path, output_md: Path):
        with output_md.open('r', encoding='utf-8') as f:
            markdown_content = f.read()

        no_refs = self.remove_references_section(markdown_content)
        text = md_to_text(no_refs)
        
        cleaned_text = clean_text(clean_text(text))
        sentences = split_into_sentences(cleaned_text)

        with output_txt.open('w', encoding='utf-8') as f:
            for sentence in sentences:
                f.write(sentence + "\n")

    def process_pdf_folder(self, input_folder: str, output_md_folder: str, output_txt_folder: str):
        input_path = Path(input_folder).resolve()
        md_path = Path(output_md_folder).resolve()
        txt_path = Path(output_txt_folder).resolve()

        md_path.mkdir(parents=True, exist_ok=True)
        txt_path.mkdir(parents=True, exist_ok=True)

        for pdf_file in input_path.glob('*.pdf'):
            try:
                pdf_file_name = pdf_file.stem
                output_md = md_path / f"{pdf_file_name}.md"
                output_txt = txt_path / f"{pdf_file_name}.txt"

                if output_md.exists() and output_txt.exists():
                    self.logger.info(f"Skipping: {pdf_file_name}")
                    continue

                self.pdf_file_absolute_path = pdf_file

                if not output_md.exists():
                    print(f"Processing {pdf_file_name}")
                    self.create_md_file(output_md)

                if not output_txt.exists():
                    self.create_txt_file(output_txt, output_md)

                print(f"Processed {pdf_file_name}")

            except Exception as e:
                self.logger.error(f"Error processing {pdf_file.name}: {str(e)}", exc_info=True)