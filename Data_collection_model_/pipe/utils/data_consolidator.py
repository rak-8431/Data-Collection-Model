# import shutil
# import logging
# from pathlib import Path

# def move_pdf_md_files_to_preprocessing_input(source_dirs, target_dir):
#     """
#     Moves all `.pdf` and `.md` files from a list of source directories
#     into a single target directory for preprocessing.

#     Args:
#         source_dirs (list of str or Path): List of directories to scan for files.
#         target_dir (str or Path): Directory where the files should be moved.

#     Raises:
#         FileNotFoundError: If any source directory does not exist.
#     """
#     target_dir = Path(target_dir)
#     target_dir.mkdir(parents=True, exist_ok=True)

#     for src in source_dirs:
#         src_path = Path(src)
#         if not src_path.exists():
#             raise FileNotFoundError(f"Source directory not found: {src_path}")

#         logging.info(f"Scanning directory: {src_path}")

#         for file_path in src_path.rglob("*"):
#             if file_path.suffix.lower() in {".pdf", ".md"} and file_path.is_file():
#                 dest_path = target_dir / file_path.name

#                 # Prevent overwriting existing files with the same name
#                 if dest_path.exists():
#                     dest_path = target_dir / f"{file_path.stem}_{file_path.stat().st_mtime_ns}{file_path.suffix}"

#                 shutil.copy2(file_path, dest_path)
#                 logging.info(f"Moved: {file_path} -> {dest_path}")



import shutil
import logging
import hashlib
from pathlib import Path

def get_file_hash(file_path):
    """Compute MD5 hash of the file content."""
    hasher = hashlib.md5()
    with open(file_path, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            hasher.update(chunk)
    return hasher.hexdigest()

def move_pdf_md_files_to_preprocessing_input(source_dirs, target_dir):
    """
    Moves all `.pdf` and `.md` files from source directories into a single target directory
    for preprocessing, skipping duplicates based on content.

    Args:
        source_dirs (list of str or Path): List of directories to scan for files.
        target_dir (str or Path): Directory where the files should be moved.

    Raises:
        FileNotFoundError: If any source directory does not exist.
    """
    target_dir = Path(target_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    for src in source_dirs:
        src_path = Path(src)
        if not src_path.exists():
            raise FileNotFoundError(f"Source directory not found: {src_path}")

        logging.info(f"Scanning directory: {src_path}")

        for file_path in src_path.rglob("*"):
            if file_path.suffix.lower() in {".pdf", ".md"} and file_path.is_file():
                dest_path = target_dir / file_path.name

                if dest_path.exists():
                    # Compare file contents
                    if get_file_hash(file_path) == get_file_hash(dest_path):
                        logging.info(f"Skipping duplicate file: {file_path}")
                        continue  # Skip as exact duplicate exists
                    else:
                        # If content differs, create a unique name
                        dest_path = target_dir / f"{file_path.stem}_{file_path.stat().st_mtime_ns}{file_path.suffix}"
                        logging.warning(f"File name exists but content differs, saving as: {dest_path}")

                shutil.copy2(file_path, dest_path)
                logging.info(f"Moved: {file_path} -> {dest_path}")
