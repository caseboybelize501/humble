import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
import numpy as np

def encode_features(df: pd.DataFrame) -> pd.DataFrame:
    df_encoded = df.copy()
    
    for col in df_encoded.columns:
        if df_encoded[col].dtype == 'object':
            le = LabelEncoder()
            df_encoded[col] = le.fit_transform(df_encoded[col].astype(str))
        elif df_encoded[col].dtype == 'float64' or df_encoded[col].dtype == 'int64':
            scaler = StandardScaler()
            df_encoded[col] = scaler.fit_transform(df_encoded[[col]])[:, 0]
    
    return df_encoded
