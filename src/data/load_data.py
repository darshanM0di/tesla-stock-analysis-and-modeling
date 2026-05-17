import pandas as pd
from typing import Optional

def load_csv(path: str, parse_dates: Optional[list]=None) -> pd.DataFrame:
    """Load a CSV into a pandas DataFrame.

    Args:
        path: path to CSV file
        parse_dates: list of columns to parse as dates
    Returns:
        DataFrame
    """
    return pd.read_csv(path, parse_dates=parse_dates)
