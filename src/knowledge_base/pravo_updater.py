import os
import yaml
import requests
from bs4 import BeautifulSoup
import schedule
import time
from datetime import datetime

def fetch_pravo_docs():
    with open('config/pravo_parser.yaml') as f:
        cfg = yaml.safe_load(f)
    
    base = cfg['base_url']
    out_dir = cfg['output_dir']
    os.makedirs(out_dir, exist_ok=True)

    for pattern in cfg['search_patterns']:
        url = f"{base}/search/?query={pattern}"
        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, 'lxml')
        # Упрощённый парсинг — в продакшене использовать API или XPath
        for link in soup.find_all('a', href=True):
            if 'document' in link['href']:
                doc_url = base + link['href']
                doc_id = link['href'].split('/')[-1]
                doc_path = os.path.join(out_dir, f"{doc_id}.html")
                with open(doc_path, 'w') as f:
                    f.write(requests.get(doc_url).text)
                print(f"Сохранён документ: {doc_id}")

def run_scheduler():
    schedule.every(cfg.get('update_interval_hours', 24)).hours.do(fetch_pravo_docs)
    while True:
        schedule.run_pending()
        time.sleep(3600)

if __name__ == "__main__":
    fetch_pravo_docs()  # Первый запуск
    run_scheduler()
