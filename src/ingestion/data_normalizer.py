import pandas as pd
import numpy as np
from typing import List, Dict, Any

def normalize_data(raw_data: List[Dict[str, Any]]) -> pd.DataFrame:
    df = pd.DataFrame(raw_data)
    # Normalize column names to lowercase and replace spaces with underscores
    df.columns = [col.lower().replace(' ', '_') for col in df.columns]
    
    # Convert all columns to appropriate types
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                df[col] = pd.to_numeric(df[col])
            except ValueError:
                pass  # Keep as string if conversion fails
    
    return df
