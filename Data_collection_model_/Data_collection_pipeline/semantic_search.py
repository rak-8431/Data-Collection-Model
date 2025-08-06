import os
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup

class PaperDownloader:
    def __init__(self, queries, pdf_folder="downloaded_pdfs",metadata_file="download_log.csv"):
        self.queries = queries
        self.pdf_folder = pdf_folder
        self.metadata_file = metadata_file
        os.makedirs(pdf_folder, exist_ok=True)
        if os.path.exists(metadata_file):
            try:
                self.metadata_df = pd.read_csv(metadata_file)
                self.downloaded_links = set(self.metadata_df["pdf_url"].dropna())
                print(f"Loaded {len(self.downloaded_links)} previously downloaded papers.")
            except Exception as e:
                print(f"Error loading metadata file: {e}")
                self.metadata_df = pd.DataFrame(columns=["Title", "pdf_url", "File_Size_KB"])
                self.downloaded_links = set()
        else:
            self.metadata_df = pd.DataFrame(columns=["Title", "pdf_url", "File_Size_KB"])
            self.downloaded_links = set()
            print("No existing metadata found. Starting fresh.")

    def sanitize_filename(self, name):
        return re.sub(r'[^\w\-_\. ]', '_', name)
    
    def fetch_arxiv_papers(self, query, max_results=10):
        print(f"Searching arXiv for: {query}")
        url = f"http://export.arxiv.org/api/query?search_query=all:{query}&start=0&max_results={max_results}"
        try:
            response = requests.get(url,timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "xml")
            papers = []
            for entry in soup.find_all("entry"):
                title = entry.title.text.strip()
                pdf_url = entry.id.text.replace("abs", "pdf")
                papers.append({"Title": title, "pdf_url": pdf_url})
            return papers
        except requests.exceptions.RequestException as e:
            print(f"Failed{e}")
            return []
        
    def fetch_semantic_scholar(self, query, max_results=10):
        print(f"Searching Semantic Scholar for: {query}")
        API_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {"query": query, "limit": max_results, "fields": "title,openAccessPdf"}
        try:
            response = requests.get(API_URL, params=params,timeout=10)
            response.raise_for_status()
            papers = []
            if response.status_code == 200:
                data = response.json()
                for paper in data.get("data", []):
                    pdf_url = paper.get("openAccessPdf", {}).get("url", None)
                    if pdf_url:
                        papers.append({"Title": paper["title"], "pdf_url": pdf_url})
            return papers
        except requests.exceptions.RequestException as e:
            print(f"Failed{e}")
            return []
        
    def fetch_pubmed_papers(self, query, max_results=10):
        print(f"Searching PubMed Central for: {query}")
        API_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        params = {"db": "pmc", "term": query, "retmax": max_results, "retmode": "json"}
        try:
            response = requests.get(API_URL, params=params,timeout=10)
            response.raise_for_status()
            papers = []
            if response.status_code == 200:
                data = response.json()
                paper_ids = data.get("esearchresult", {}).get("idlist", [])
                for pmc_id in paper_ids:
                    article_url = f"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC{pmc_id}/"
                    pdf_url = self.get_pmc_pdf_url(article_url)
                    if pdf_url:
                        papers.append({"Title": f"PMC Paper {pmc_id}", "pdf_url": pdf_url})
            return papers
        except requests.exceptions.RequestException as e:
            print(f"Failed{e}")
            return []
        
    def get_pmc_pdf_url(self, article_url):
        try:
            response = requests.get(article_url)
            if response.status_code != 200:
                return None
            soup = BeautifulSoup(response.text, "html.parser")
            pdf_link = soup.find("a", string="PDF")
            if pdf_link and pdf_link["href"]:
                return f"https://www.ncbi.nlm.nih.gov{pdf_link['href']}"
        except Exception as e:
            print(f"Error extracting PDF URL from {article_url}: {e}")
        return None
    
    def download_pdf(self, paper):
        title, pdf_url = paper["Title"], paper["pdf_url"]
        safe_title = self.sanitize_filename(title)
        filename = f"{self.pdf_folder}/{safe_title}.pdf"
        if pdf_url in self.downloaded_links:
            print(f"Already downloaded: {title}")
            return None
        try:
            response = requests.get(pdf_url, stream=True, timeout=15)
            if response.status_code == 200:
                with open(filename, "wb") as f:
                    f.write(response.content)
                print(f"Downloaded: {title}")
                return filename
            else:
                print(f"Failed to download {title}. Status code: {response.status_code}")
        except Exception as e:
            print(f"Error downloading {title}: {e}")
        return None
    
    def save_metadata(self, papers):
        new_data = []
        for paper in papers:
            filename = f"{self.pdf_folder}/{self.sanitize_filename(paper['Title'])}.pdf"
            if os.path.exists(filename):
                size_kb = round(os.path.getsize(filename) / 1024, 2)
                new_data.append({
                    "Title": paper["Title"],
                    "pdf_url": paper["pdf_url"],
                    "File_Size_KB": size_kb
                })
        if new_data:
            new_df = pd.DataFrame(new_data)
            self.metadata_df = pd.concat([self.metadata_df, new_df], ignore_index=True)[
                ["Title", "pdf_url", "File_Size_KB"]]
            self.metadata_df.to_csv(self.metadata_file, index=False)
            print(f"Metadata updated. Total entries: {len(self.metadata_df)}")
        else:
            print("No metadata to update.")
            
    def run(self):
        for query in self.queries:
            print(f"\nProcessing query: {query}")
            arxiv = self.fetch_arxiv_papers(query, max_results=50)
            semsch = self.fetch_semantic_scholar(query, max_results=50)
            pubmed = self.fetch_pubmed_papers(query, max_results=50)
            all_papers = arxiv + semsch + pubmed
            print(f"Total papers found: {len(all_papers)}")
            downloaded_papers = []
            for paper in all_papers:
                pdf = self.download_pdf(paper)
                if pdf:
                    downloaded_papers.append(paper)
            self.save_metadata(downloaded_papers)

# Run the class
if __name__ == "__main__":
    search_terms = []
    downloader = PaperDownloader(search_terms)
    downloader.run()
