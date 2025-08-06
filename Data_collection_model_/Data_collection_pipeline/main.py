import os
from .crawl import SearchAPI, WebScraperRunner
from .semantic_search import PaperDownloader
from .wikipedia_proc import WikipediaProcessor
from .config.path import base_dir, output_dir, web_articles_folder, papers_dir, wikipedia_dir, web_csv, wiki_csv, paper_csv
from .config.key import API_KEYS

def main_pipeline(input_queries, key, apis_to_use=None, num_results=10):
    if apis_to_use is None:
        apis_to_use = ["SerpAPI"]  

    output = output_dir
    web_articles = web_articles_folder
    papers_pdf = papers_dir
    wikipedia_ = wikipedia_dir

    for path in [output, web_articles, papers_pdf, wikipedia_]:
        os.makedirs(path, exist_ok=True)

    web_ = web_csv
    wiki_metadata = wiki_csv
    paper_meta = paper_csv

    # Conditionally assign API keys
    serp_api_key = key.get("SERP_API_KEY") if "SerpAPI" in apis_to_use else None
    google_api_key = key.get("GOOGLE_API_KEY") if "Google Custom Search" in apis_to_use else None
    search_engine_id = key.get("SEARCH_ENGINE_ID") if "Google Custom Search" in apis_to_use else None
    tavli_api_key = key.get("TAVLI_API_KEY") if "Tavily" in apis_to_use else None

    # Setup Search API with selected keys
    search_api = SearchAPI(
        serp_api_key=serp_api_key,
        google_api_key=google_api_key,
        search_engine_id=search_engine_id,
        tavli_api_key=tavli_api_key
    )

    # 1. Web scraping
    print("=== Running Web Scraper ===")
    web_scraper = WebScraperRunner(
        input_queries,
        search_api,
        log_file=web_,
        folder=web_articles
    )
    web_scraper.run(apis_to_use=apis_to_use, num_results=num_results)

    # 2. Paper Downloader
    print("\n=== Running Paper Downloader ===")
    paper_downloader = PaperDownloader(input_queries,
                                       pdf_folder=papers_pdf,
                                       metadata_file=paper_meta)
    paper_downloader.run()

    # 3. Wikipedia Processor
    print("\n=== Running Wikipedia Processor ===")
    wiki_processor = WikipediaProcessor(metadata_csv=wiki_metadata,
                                        output_folder=wikipedia_)
    for query in input_queries:
        wiki_processor.process_search_results(query)

if __name__ == "__main__":
    input_queries = [
        
    ]
    main_pipeline(input_queries, API_KEYS, apis_to_use=["SerpAPI"], num_results=10)
