import asyncio
import uuid
import httpx
import requests
from googlesearch import search
from serpapi import GoogleSearch
from urllib.parse import urlparse, urlunparse
from .config.key import API_KEYS
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator
from .save_file_log import ensure_log_file_exists, load_existing_links, save_csv_log, to_md

def normalize_url(url):
    """Normalize URL to avoid duplicates caused by minor differences."""
    parsed = urlparse(url)
    scheme = parsed.scheme.lower() if parsed.scheme else "http"
    netloc = parsed.netloc.lower().replace("www.", "")
    path = parsed.path.rstrip('/')
    normalized = urlunparse((scheme, netloc, path, '', '', ''))
    return normalized

class SearchAPI:
    def __init__(self, serp_api_key=None, google_api_key=None, search_engine_id=None, tavli_api_key=None):
        self.serp_api_key = serp_api_key
        self.google_api_key = google_api_key
        self.search_engine_id = search_engine_id
        self.tavli_api_key = tavli_api_key

    def serp_google_search(self, query, num_results=10):
        if not self.serp_api_key:
            return []
        try:
            params = {"q": query, "num": num_results, "hl": "en", "gl": "us", "api_key": self.serp_api_key}
            search = GoogleSearch(params)
            results = search.get_dict()
            return [res["link"] for res in results.get("organic_results", [])]
        except Exception as e:
            print(f"SerpAPI error: {e}")
            return []
        
    def tavli_search(self, query):
        if not self.tavli_api_key:
            return []
        try:
            url = "https://api.tavily.com/search"
            payload = {"query": query, "search_depth": "basic", "max_results": 30}
            headers = {"Authorization": self.tavli_api_key, "Content-Type": "application/json"}
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            response.raise_for_status()
            return [item.get("url") for item in response.json().get("results", []) if item.get("url")]
        except Exception as e:
            print(f"Tavily API error: {e}")
            return []
        
    def google_search(self, query):
        try:
            return list(search(query, num_results=10, sleep_interval=5))
        except Exception as e:
            print(f"googlesearch error: {e}")
            return []
        
    def native_google_search(self, query, **params):
        if not self.google_api_key or not self.search_engine_id:
            return {}
        try:
            base_url = 'https://www.googleapis.com/customsearch/v1'
            full_params = {'key': self.google_api_key, 'cx': self.search_engine_id, 'q': query, **params}
            response = httpx.get(base_url, params=full_params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Google Custom Search API error: {e}")
            return {}
        
    def ggle_search_api(self, query):
        results = []
        for i in range(1, 20, 10):
            data = self.native_google_search(query, start=i)
            results.extend(data.get("items", []))
        return [item["link"] for item in results if "link" in item]
    
    def search_all(self, query, apis_to_use, num_results):
        results = {}
        if "SerpAPI" in apis_to_use:
            results["SerpAPI"] = self.serp_google_search(query, num_results)
        if "Tavily" in apis_to_use:
            results["Tavily"] = self.tavli_search(query)
        if "Google Custom Search" in apis_to_use:
            results["Google Custom Search"] = self.ggle_search_api(query)
        if "Google Search (Python Library)" in apis_to_use:
            results["Google Search (Python Library)"] = self.google_search(query)
        return results
    
class WebScraperRunner:
    def __init__(self, keywords, search_api: SearchAPI, log_file, folder):
        self.keywords = keywords
        self.search_api = search_api
        self.log_file = log_file
        self.folder = folder
        ensure_log_file_exists(self.log_file)
        self.existing_links = set(normalize_url(link) for link in load_existing_links(self.log_file))
        self.web_links = set()


    def run_search(self, apis_to_use, num_results):
        for word in self.keywords:
            query = f'''{word} ("blog" OR "article")'''
            search_results = self.search_api.search_all(query, apis_to_use, num_results)

            for source, links in search_results.items():
                print(f"[{source}] Found {len(links)} links for query '{query}'")
                normalized_links = [normalize_url(link) for link in links]
                duplicates = [link for link in normalized_links if link in self.existing_links]

                new_links = [
                link for link in normalized_links
                if link not in self.existing_links and not any(domain in link for domain in ["wiki", "ieee"])
            ]

                self.web_links.update(new_links)
                print(f"   - Already downloaded (duplicates): {len(duplicates)}")
            print(f"Total unique links so far: {len(self.web_links)}")


    def filter_links(self):
         return list(self.web_links)
    async def scrape_urls(self, urls):
        md_generator = DefaultMarkdownGenerator(options={
            "ignore_links": True, "ignore_images": True, "skip_internal_links": True,
            "escape_html": False, "body_width": 140
        })
        config = CrawlerRunConfig(
            target_elements=["article", "p", "div", "span", "h1", "h2", "h3", "h4", "h5", "h6"],
            excluded_tags=['form', 'header', 'footer', 'nav', 'select', 'options'],
            page_timeout=40000,
            exclude_external_links=True,
            markdown_generator=md_generator
        )
        async with AsyncWebCrawler(verbose=True) as crawler:
            try:
                return await crawler.arun_many(urls=urls, word_count_threshold=100, bypass_cache=True, verbose=True, config=config)
            except Exception as e:
                print(f"Error during async crawling: {e}")
                return []
            
    def process_results(self, results):
        for result in results:
            try:
                if not result or not hasattr(result, "markdown"):
                    continue
                content = result.markdown
                if not content.strip() or len(content.split()) < 20:
                    continue
                
                normalized_url = normalize_url(result.url)

                if normalized_url in self.existing_links:
                    continue
                unique_id = uuid.uuid4().hex[:8]
                filename = f"md_{unique_id}.md"
                file_loc = to_md(content, filename, folder=self.folder)
                save_csv_log(result.url, filename, file_loc, self.log_file)
                self.existing_links.add(normalized_url)
            except Exception as e:
                print(f"Error processing result: {e}")

    def run(self, apis_to_use, num_results):
        self.run_search(apis_to_use, num_results)
        urls = self.filter_links()
        if not urls:
            print("No valid URLs to scrape.")
            return
        try:
            results = asyncio.run(self.scrape_urls(urls))
            self.process_results(results)
        except Exception as e:
            print(f"Unhandled error: {e}")
