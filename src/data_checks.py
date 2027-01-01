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
        
def numeric_drift_report(
    baseline_data : pd.DataFrame,
    new_data : pd.DataFrame,
    column : str,
    threshold_percent : float = 20.0,
) -> dict[str, float | bool]:
    
    """Compare a numeric column's mean and flag a large percentage change."""
    
    if baseline_data.empty or new_data.empty:
        raise ValueError("Both datasets must contain atlesat on row.")
    
    if threshold_percent < 0:
        raise ValueError("Threshold percent must be zero or greater.")
    
    if column not in baseline_data.columns or column not in new_data.columns:
        raise ValueError(f"Column '{column}' must exist in both datasets.")
    
    validate_numeric_columns(baseline_data, [column])
    validate_numeric_columns(new_data, [column])    
    
    baseline_average = baseline_data[column].mean()
    new_average = new_data[column].mean()
    if pd.isna(baseline_average) or pd.isna(new_average):
        raise ValueError(f"Column '{column}' needs atleast one numeric value in each dataset.")
    
    
    if baseline_average == 0:
        raise ValueError("Cannot Calculate percentage drift whwen the baseline average is zero.")
    
    change_percent = ((abs(new_average - baseline_average) / abs(baseline_average)) * 100)
    
    return {
    "baseline_average": float(baseline_average),
    "new_average": float(new_average),
    "change_percent": float(change_percent),
    "possible_drift": bool(change_percent > threshold_percent),
    }