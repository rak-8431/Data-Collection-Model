import os
import pandas as pd
import wikipedia
from markdownify import markdownify as md
import hashlib


class WikipediaProcessor:
    def __init__(self, metadata_csv='wiki_metadata.csv', output_folder="wikipedia_output"):
        self.metadata_csv = metadata_csv
        self.metadata_df = self._load_metadata()
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)

    def _load_metadata(self):
        if os.path.exists(self.metadata_csv):
            return pd.read_csv(self.metadata_csv)
        else:
            return pd.DataFrame(columns=['Title', 'file_name', 'file_size', 'url', 'content_hash'])

    def fetch_page(self, title):
        try:
            page = wikipedia.page(title)
            return page.title, page.content, page.url
        except wikipedia.exceptions.DisambiguationError as e:
            print(f"Disambiguation for '{title}', trying first option: {e.options[0]}")
            try:
                page = wikipedia.page(e.options[0])
                return page.title, page.content, page.url
            except:
                return None, None, None
        except (wikipedia.exceptions.PageError, wikipedia.exceptions.RedirectError,
                wikipedia.exceptions.HTTPTimeoutError) as e:
            print(f"Error fetching '{title}': {e}")
            return None, None, None

    def convert_to_markdown(self, content):
        return md(content)

    def generate_filename(self, title):
        return title.replace(" ", "-")[:25] + ".md"

    def save_markdown(self, content, title):
        filename = self.generate_filename(title)
        filepath = os.path.join(self.output_folder, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return filename

    def get_content_hash(self, content):
        return hashlib.md5(content.encode('utf-8')).hexdigest()

    def update_metadata(self, title, filename, size_mb, url, content_hash):
        # Ensure hash column exists
        if 'content_hash' not in self.metadata_df.columns:
            self.metadata_df['content_hash'] = ""

        # Check for duplicate by URL
        if url in self.metadata_df['url'].values:
            print(f"Already processed by URL: {title}")
            return False

        # Check for duplicate by content hash
        if content_hash in self.metadata_df['content_hash'].values:
            print(f"Duplicate content detected for {title}. Skipping.")
            return False

        new_row = {
            'Title': title,
            'file_name': filename,
            'file_size': size_mb,
            'url': url,
            'content_hash': content_hash
        }
        self.metadata_df = pd.concat([self.metadata_df, pd.DataFrame([new_row])], ignore_index=True)
        self.metadata_df.to_csv(self.metadata_csv, index=False)
        return True

    def process_title(self, title):
        actual_title, content, url = self.fetch_page(title)
        if actual_title and content:
            md_content = self.convert_to_markdown(content)
            content_hash = self.get_content_hash(md_content)

            # Check for duplication
            if url in self.metadata_df['url'].values:
                print(f"Skipping '{actual_title}' — already processed by URL.")
                return
            if content_hash in self.metadata_df['content_hash'].values:
                print(f"Skipping '{actual_title}' — duplicate content.")
                return

            filename = self.save_markdown(md_content, actual_title)
            size_bytes = len(md_content.encode('utf-8'))
            size_mb = round(size_bytes / (1024 * 1024), 2)

            if self.update_metadata(actual_title, filename, size_mb, url, content_hash):
                print(f"Saved: {filename} ({size_mb} MB) and updated metadata.")
        else:
            print(f"Failed to process: {title}")

    def process_search_results(self, query, max_results=10):
        results = wikipedia.search(query, results=max_results)
        for title in results:
            self.process_title(title)


if __name__ == '__main__':
    p = WikipediaProcessor()
    query = "Computer networks"  # Example query
    p.process_search_results(query, max_results=15)
