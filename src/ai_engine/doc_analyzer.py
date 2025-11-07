import os
import re
from src.knowledge_base.regulation_loader import load_regulations

def analyze_document(doc_path):
    # Заглушка: в реальности — NLP + сравнение с базой требований
    regulations = load_regulations()
    gaps = []
    with open(doc_path, 'r', errors='ignore') as f:
        content = f.read()
    for req in regulations:
        if 'keyword' in req and req['keyword'] not in content:
            gaps.append({
                'requirement': req['title'],
                'missing': req['keyword'],
                'source': req['source']
            })
    return {
        'document': os.path.basename(doc_path),
        'compliant': len(gaps) == 0,
        'gaps': gaps
    }
