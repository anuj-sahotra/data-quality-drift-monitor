import pandas as pd

def missing_value_report(data : pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages for each column."""
    missing_count = data.isna().sum()
    missing_percent = (missing_count / len(data)) * 100
    
    report = pd.DataFrame({
        "missing_count" : missing_count,
        "missing_percent" : missing_percent.round(2),
    })
    
    return report.sort_values(
        by = "missing_percent",
        ascending=False,
    )
    
def duplicate_row_report(data : pd.DataFrame) -> int:
    """Return number of duplicate rows."""
    return int(data.duplicated().sum())