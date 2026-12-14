import pandas as pd
import numpy as np
import os
from datetime import datetime

# ======================
# CONFIGURATION
# ======================
RAW_DATA_PATH = "../01_Raw_Data/Raw-UPI-Dataset-Final.csv"
PROCESSED_DATA_PATH = "../02_Processed_Data/cleaned_upi_transactions.csv"

def extract_data(path: str) -> pd.DataFrame:
    """Extract raw data from CSV"""
    print("1. Extracting data...")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Raw data not found at: {path}")
    
    df = pd.read_csv(path)
    print(f"   → Extracted {len(df):,} rows and {df.shape[1]} columns")
    return df

def validate_data(df: pd.DataFrame) -> None:
    """Basic data validation checks"""
    print("2. Running data validation...")
    
    # Check for duplicate transaction_ids
    duplicate_count = df['transaction_id'].duplicated().sum()
    print(f"   → Duplicate transaction_ids: {duplicate_count}")
    
    if duplicate_count > 0:
        print("   ⚠️ Warning: Duplicates found. They will be removed.")
    
    # Check critical columns for nulls
    critical_cols = ['transaction_id', 'timestamp', 'amount', 'status', 'transaction_type']
    for col in critical_cols:
        null_count = df[col].isnull().sum()
        if null_count > 0:
            print(f"   ⚠️ Warning: {col} has {null_count} null values")
    
    print("   → Validation completed")

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and transform the data"""
    print("3. Starting transformation...")
    
    df = df.copy()
    
    # Remove duplicates if any
    initial_rows = len(df)
    df = df.drop_duplicates(subset=['transaction_id'], keep='first')
    removed = initial_rows - len(df)
    if removed > 0:
        print(f"   → Removed {removed} duplicate rows")
    
    # Convert timestamp
    df['timestamp'] = pd.to_datetime(df['timestamp'], format='%d-%m-%Y %H:%M', errors='coerce')
    
    # Check for failed timestamp conversions
    invalid_timestamps = df['timestamp'].isnull().sum()
    if invalid_timestamps > 0:
        print(f"   ⚠️ Warning: {invalid_timestamps} timestamps could not be converted")
    
    # Create time-based features
    df['transaction_date'] = df['timestamp'].dt.date
    df['transaction_hour'] = df['timestamp'].dt.hour
    df['day_of_week'] = df['timestamp'].dt.day_name()
    df['is_weekend'] = df['timestamp'].dt.dayofweek >= 5
    df['month'] = df['timestamp'].dt.month
    df['year'] = df['timestamp'].dt.year
    
    # Amount category
    def categorize_amount(amount):
        if pd.isna(amount):
            return 'Unknown'
        elif amount < 500:
            return 'Low'
        elif amount < 2000:
            return 'Medium'
        elif amount < 10000:
            return 'High'
        else:
            return 'Very High'
    
    df['amount_category'] = df['amount'].apply(categorize_amount)
    
    # Merchant transaction flag
    df['is_merchant_transaction'] = df['merchant_id'].notna()
    
    print("   → Transformation completed")
    return df

def generate_quality_report(df: pd.DataFrame) -> None:
    """Print final data quality summary"""
    print("\n4. Data Quality Summary:")
    print(f"   → Final rows: {len(df):,}")
    print(f"   → Final columns: {df.shape[1]}")
    print(f"   → Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    print(f"   → Success rate: {(df['status'] == 'SUCCESS').mean()*100:.2f}%")
    print(f"   → Fraud rate: {(df['is_fraud'] == 1).mean()*100:.2f}%")
    print(f"   → Merchant transactions: {df['is_merchant_transaction'].mean()*100:.2f}%")

def load_data(df: pd.DataFrame, path: str) -> None:
    """Save cleaned data"""
    print("\n5. Saving cleaned data...")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df.to_csv(path, index=False)
    print(f"   → Saved successfully to: {path}")

def run_etl():
    """Main ETL pipeline"""
    print("=" * 55)
    print("UPI Pulse - ETL Pipeline")
    print("=" * 55)
    
    # Extract
    df_raw = extract_data(RAW_DATA_PATH)
    
    # Validate
    validate_data(df_raw)
    
    # Transform
    df_clean = transform_data(df_raw)
    
    # Quality Report
    generate_quality_report(df_clean)
    
    # Load
    load_data(df_clean, PROCESSED_DATA_PATH)
    
    print("\n" + "=" * 55)
    print("ETL Pipeline Completed Successfully")
    print("=" * 55)
    
    return df_clean

if __name__ == "__main__":
    df_final = run_etl()