-- =====================================================
-- UPI Pulse - Database Schema
-- =====================================================

-- Drop tables if they already exist (for re-runs)
DROP TABLE IF EXISTS fact_transactions CASCADE;
DROP TABLE IF EXISTS dim_bank CASCADE;
DROP TABLE IF EXISTS dim_date CASCADE;
DROP TABLE IF EXISTS dim_location CASCADE;
DROP TABLE IF EXISTS dim_device CASCADE;
DROP TABLE IF EXISTS dim_transaction_type CASCADE;

-- =====================================================
-- 1. Dimension: Banks
-- =====================================================
CREATE TABLE dim_bank (
    bank_id         SERIAL PRIMARY KEY,
    bank_name       VARCHAR(100) UNIQUE NOT NULL
);

-- =====================================================
-- 2. Dimension: Date
-- =====================================================
CREATE TABLE dim_date (
    date_id         SERIAL PRIMARY KEY,
    full_date       DATE UNIQUE NOT NULL,
    year            INT,
    month           INT,
    day_of_week     VARCHAR(15),
    is_weekend      BOOLEAN
);

-- =====================================================
-- 3. Dimension: Location
-- =====================================================
CREATE TABLE dim_location (
    location_id     SERIAL PRIMARY KEY,
    city            VARCHAR(100) UNIQUE NOT NULL,
    latitude        DECIMAL(9,6),
    longitude       DECIMAL(9,6)
);

-- =====================================================
-- 4. Dimension: Device
-- =====================================================
CREATE TABLE dim_device (
    device_id       SERIAL PRIMARY KEY,
    device_type     VARCHAR(20) UNIQUE NOT NULL
);

-- =====================================================
-- 5. Dimension: Transaction Type
-- =====================================================
CREATE TABLE dim_transaction_type (
    type_id         SERIAL PRIMARY KEY,
    transaction_type VARCHAR(30) UNIQUE NOT NULL
);

-- =====================================================
-- 6. Fact Table: Transactions
-- =====================================================
CREATE TABLE fact_transactions (
    transaction_id          VARCHAR(50) PRIMARY KEY,
    timestamp               TIMESTAMP NOT NULL,
    amount                  DECIMAL(12,2) NOT NULL,
    status                  VARCHAR(20) NOT NULL,
    is_fraud                BOOLEAN NOT NULL,
    amount_category         VARCHAR(20),
    is_merchant_transaction BOOLEAN,
    merchant_category       VARCHAR(50),
    
    -- Foreign Keys
    sender_bank_id          INT REFERENCES dim_bank(bank_id),
    receiver_bank_id        INT REFERENCES dim_bank(bank_id),
    date_id                 INT REFERENCES dim_date(date_id),
    location_id             INT REFERENCES dim_location(location_id),
    device_id               INT REFERENCES dim_device(device_id),
    type_id                 INT REFERENCES dim_transaction_type(type_id),
    
    -- Additional useful columns
    transaction_hour        INT,
    user_upi_id             VARCHAR(100),
    receiver_upi_id         VARCHAR(100)
);

-- =====================================================
-- Indexes for better query performance
-- =====================================================
CREATE INDEX idx_fact_timestamp ON fact_transactions(timestamp);
CREATE INDEX idx_fact_status ON fact_transactions(status);
CREATE INDEX idx_fact_amount ON fact_transactions(amount);
CREATE INDEX idx_fact_is_fraud ON fact_transactions(is_fraud);
CREATE INDEX idx_fact_sender_bank ON fact_transactions(sender_bank_id);
CREATE INDEX idx_fact_date ON fact_transactions(date_id);