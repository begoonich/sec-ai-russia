import pandas as pd
from src.utils.cb_rf_formatter import format_for_cb_rf

def export_compliance_report(result, format='cb_rf'):
    df = pd.DataFrame(result['gaps'])
    if format == 'cb_rf':
        output = format_for_cb_rf(df)
        path = f"data/reports/report_{result['document']}_cb_rf.xlsx"
        output.to_excel(path, index=False)
        return path
    return None
