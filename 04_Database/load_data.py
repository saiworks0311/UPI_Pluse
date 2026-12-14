import pandas as pd
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime

# ======================
# DATABASE CONNECTION
# ======================
DB_CONFIG = {
    "host": "localhost",
    "database": "upi_pulse",
    "user": "postgres",          # change if different
    "password": "Divyashree@138",  # ← CHANGE THIS
    "port": "5432"
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def load_dimensions(df, conn):
    cursor = conn.cursor()
    
    print("Loading Dimension Tables...")

    # 1. dim_bank
    banks = pd.concat([df['sender_bank'], df['receiver_bank']]).dropna().unique()
    for bank in banks:
        cursor.execute(
            "INSERT INTO dim_bank (bank_name) VALUES (%s) ON CONFLICT (bank_name) DO NOTHING",
            (bank,)
        )
    print(f"   → dim_bank loaded ({len(banks)} banks)")

    # banks

    # 2. dim_device
    devices = df['device_type'].dropna().unique()
    for device in devices:
        cursor.execute(
            "INSERT INTO dim_device (device_type) VALUES (%s) ON CONFLICT (device_type) DO NOTHING",
            (device,)
        )
    print(f"   → dim_device loaded ({len(devices)} devices)")

    # 3. dim_transaction_type
    types = df['transaction_type'].dropna().unique()
    for t in types:
        cursor.execute(
            "INSERT INTO dim_transaction_type (transaction_type) VALUES (%s) ON CONFLICT (transaction_type) DO NOTHING",
            (t,)
        )
    print(f"   → dim_transaction_type loaded ({len(types)} types)")

    # 4. dim_location
    locations = df[['city', 'latitude', 'longitude']].drop_duplicates()
    for _, row in locations.iterrows():
        cursor.execute(
            """
            INSERT INTO dim_location (city, latitude, longitude)
            VALUES (%s, %s, %s)
            ON CONFLICT (city) DO NOTHING
            """,
            (row['city'], row['latitude'], row['longitude'])
        )
    print(f"   → dim_location loaded ({len(locations)} cities)")

    # 5. dim_date
    dates = df[['transaction_date', 'year', 'month', 'day_of_week', 'is_weekend']].drop_duplicates()
    for _, row in dates.iterrows():
        cursor.execute(
            """
            INSERT INTO dim_date (full_date, year, month, day_of_week, is_weekend)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (full_date) DO NOTHING
            """,
            (row['transaction_date'], row['year'], row['month'], row['day_of_week'], row['is_weekend'])
        )
    print(f"   → dim_date loaded ({len(dates)} dates)")

    conn.commit()
    cursor.close()
    print("All dimension tables loaded successfully.\n")

def load_fact_table(df, conn):
    cursor = conn.cursor()
    print("Loading Fact Table (this may take 1-3 minutes)...")

    # Create lookup dictionaries for foreign keys
    cursor.execute("SELECT bank_id, bank_name FROM dim_bank")
    bank_map = {name: id for id, name in cursor.fetchall()}

    cursor.execute("SELECT device_id, device_type FROM dim_device")
    device_map = {name: id for id, name in cursor.fetchall()}

    cursor.execute("SELECT type_id, transaction_type FROM dim_transaction_type")
    type_map = {name: id for id, name in cursor.fetchall()}

    cursor.execute("SELECT location_id, city FROM dim_location")
    location_map = {name: id for id, name in cursor.fetchall()}

    cursor.execute("SELECT date_id, full_date FROM dim_date")
    date_map = {str(date): id for id, date in cursor.fetchall()}

    # Prepare data for bulk insert
    records = []
    for _, row in df.iterrows():
        record = (
            row['transaction_id'],
            row['timestamp'],
            row['amount'],
            row['status'],
            bool(row['is_fraud']),
            row['amount_category'],
            bool(row['is_merchant_transaction']),
            row['merchant_category'] if pd.notna(row['merchant_category']) else None,
            bank_map.get(row['sender_bank']),
            bank_map.get(row['receiver_bank']),
            date_map.get(str(row['transaction_date'])),
            location_map.get(row['city']),
            device_map.get(row['device_type']),
            type_map.get(row['transaction_type']),
            row['transaction_hour'],
            row['user_upi_id'],
            row['receiver_upi_id']
        )
        records.append(record)

    insert_query = """
        INSERT INTO fact_transactions (
            transaction_id, timestamp, amount, status, is_fraud,
            amount_category, is_merchant_transaction, merchant_category,
            sender_bank_id, receiver_bank_id, date_id, location_id,
            device_id, type_id, transaction_hour, user_upi_id, receiver_upi_id
        ) VALUES %s
        ON CONFLICT (transaction_id) DO NOTHING
    """

    execute_values(cursor, insert_query, records, page_size=1000)
    conn.commit()
    cursor.close()
    print(f"   → fact_transactions loaded ({len(records):,} rows)")

def main():
    print("=" * 55)
    print("UPI Pulse - Loading Data into PostgreSQL")
    print("=" * 55)

    # Load cleaned data
    print("Reading cleaned data...")
    df = pd.read_csv("../02_Processed_Data/cleaned_upi_transactions.csv")
    
    # Convert timestamp and date columns properly
    df['timestamp'] = pd.to_datetime(df['timestamp'], format='%d-%m-%Y %H:%M', dayfirst=True)
    df['transaction_date'] = pd.to_datetime(df['transaction_date'], format='%d-%m-%Y', dayfirst=True).dt.date

    print(f"Loaded {len(df):,} rows\n")

    # Connect to database
    conn = get_connection()

    try:
        load_dimensions(df, conn)
        load_fact_table(df, conn)
        print("\n" + "=" * 55)
        print("Data loading completed successfully!")
        print("=" * 55)
    except Exception as e:
        print("Error occurred:", e)
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    main()