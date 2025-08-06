# utils/text_utils.py
import re
import markdown
from bs4 import BeautifulSoup
from langdetect import detect
import logging
from pathlib import Path

def setup_logging(log_file_path: Path):
    log_file_path.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(str(log_file_path), mode='w', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    logging.info("🔧 Logging is set up.")

def md_to_text(md_content: str) -> str:
    html_content = markdown.markdown(md_content)
    soup = BeautifulSoup(html_content, "html.parser")
    return soup.get_text()

def clean_text(raw_text: str) -> str:
    content = re.sub(r'```.*?```', '', raw_text, flags=re.DOTALL)
    content = re.sub(r'`[^`]*`', '', content)
    content = re.sub(r'!\[.*?\]\(.*?\)', '', content)
    content = re.sub(r'\[.*?\]\(.*?\)', '', content)
    content = re.sub(r'^\s*\|.*\|\s*$', '', content, flags=re.MULTILINE)
    content = re.sub(r'\b[a-zA-Z]\b', '', content)
    content = re.sub(r'\b\d+(\.\d+)*\b', '', content)
    content = re.sub(r'[#*_~>`]', '', content)
    content = re.sub(r'\b[\w\s]{2,}\.{2,}', '', content)
    content = re.sub(r'\d+', '', content)
    content = re.sub(r'[-/]', ' ', content)
    content = re.sub(r'[^A-Za-z.\n ]', '', content)
    content = re.sub(r'\s+', ' ', content)
    content = re.sub(r'\n+', '\n', content)
    content = re.sub(r'\b[a-zA-Z]\b', '', content)
    content = re.sub(r'\b(\w+)( \1\b)+', r'\1', content, flags=re.IGNORECASE)
    return content.strip()

def is_english(sentence: str) -> bool:
    try:
        return detect(sentence.strip()) == 'en'
    except:
        return False

def split_into_sentences(text: str) -> list:
    sentences = re.split(r'(?<=[。！？.!?])\s*', text)
    return [s.strip() for s in sentences if s.strip() and is_english(s)]

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()