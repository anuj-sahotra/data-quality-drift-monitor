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

def validate_required_columns(data : pd.DataFrame, required_columns : list[str]) -> None:
    
    """Raise a clear error if required columns are missing"""
    
    missing_columns = [
        column 
        for column in required_columns
        if column not in data.columns
    ]
    
    if missing_columns:
        missing_names = ", ".join(missing_columns)
        raise ValueError(f"Missing required columns: {missing_names}")
    
def validate_numeric_columns(data: pd.DataFrame, columns : list[str]) -> None:
    """Raise a clear error if the column contains non numeric values."""
    for column in columns:
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise ValueError(f"Column '{column}' must contain numbers.")