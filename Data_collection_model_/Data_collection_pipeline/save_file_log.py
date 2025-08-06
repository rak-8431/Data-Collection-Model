import os
import csv
import pandas as pd
import markdown2
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from datetime import datetime
import uuid

base_dir = os.path.dirname(os.path.abspath(__file__))

def get_full_path(rel_path):
    return os.path.join(base_dir, rel_path)

def ensure_log_file_exists(csv_file):
    csv_file = get_full_path(csv_file)
    os.makedirs(os.path.dirname(csv_file), exist_ok=True)

    if not os.path.isfile(csv_file):
        with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Link", "Filename", "File Size (KB)", "Timestamp"])
        print(f"Created log file: {csv_file}")

def load_existing_links(csv_file):
    csv_file = get_full_path(csv_file)
    try:
        df = pd.read_csv(csv_file)
        return set(df["Link"])
    except FileNotFoundError:
        return set()
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return set()

def download_pdf(link, pdf_folder):
    unique_id = uuid.uuid4().hex[:8]
    folder_path = get_full_path(pdf_folder)
    os.makedirs(folder_path, exist_ok=True)
    
    filename = f"pdf_{unique_id}.pdf"
    filepath = os.path.join(folder_path, filename)

    try:
        response = requests.get(link, stream=True, timeout=10)
        if response.status_code == 200:
            with open(filepath, "wb") as f:
                f.write(response.content)
            print(f"Downloaded: {link}")
            return filepath
        else:
            print(f"Failed to download {link}. Status code: {response.status_code}")
    except Exception as e:
        print(f"Error downloading {link}: {e}")
    return None

def to_md(content, filename, folder=None):
    try:
        if folder:
            folder_path = get_full_path(folder)
            Path(folder_path).mkdir(parents=True, exist_ok=True)
            fileloc = os.path.join(folder_path, filename)
        else:
            fileloc = get_full_path(filename)

        with open(fileloc, "w", encoding="utf-8") as md_file:
            md_file.write(content)
        return fileloc

    except FileNotFoundError:
        return f"Error: The specified path '{fileloc}' is invalid."
    except PermissionError:
        return f"Error: Permission denied for writing to '{fileloc}'."
    except OSError as e:
        return f"OS error occurred while handling '{fileloc}': {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

def save_csv_log(link, filename, file_loc, log_file):
    log_file = get_full_path(log_file)
    try:
        if os.path.exists(file_loc):
            file_size_kb = round(os.path.getsize(file_loc) / 1024, 2)
        else:
            print(f"Warning: {file_loc} not found.")
            file_size_kb = 0

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file_exists = os.path.isfile(log_file)

        os.makedirs(os.path.dirname(log_file), exist_ok=True)

        with open(log_file, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Link", "Filename", "File Size (KB)", "Timestamp"])
            writer.writerow([link, filename, file_size_kb, timestamp])

        print(f"Log saved: {log_file}")

    except PermissionError:
        print(f"Error: Permission denied when accessing '{log_file}'.")
    except FileNotFoundError:
        print(f"Error: The log file path '{log_file}' is invalid.")
    except OSError as e:
        print(f"OS error occurred while writing to '{log_file}': {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")