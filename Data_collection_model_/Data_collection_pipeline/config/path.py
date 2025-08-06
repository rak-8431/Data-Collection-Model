import os
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_dir = os.path.join(base_dir,"output")
web_articles_folder = os.path.join(output_dir, "data","web_articles")
papers_dir = os.path.join(output_dir, "data","paper")
wikipedia_dir = os.path.join(output_dir, "data","wikipedia")
web_csv=os.path.join(output_dir,"metadata","web_article.csv")
wiki_csv = os.path.join(output_dir,"metadata","wikipedia.csv")
paper_csv = os.path.join(output_dir, "metadata","paper.csv")