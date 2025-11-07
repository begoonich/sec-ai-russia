import pandas as pd

def format_for_cb_rf(df):
    # Пример формата СТО БР ИББС
    mapping = {
        'requirement': 'Требование',
        'missing': 'Выявленное несоответствие',
        'source': 'Источник требования'
    }
    return df.rename(columns=mapping)
