CREATE TABLE IF NOT EXISTS sales (
    order_id VARCHAR PRIMARY KEY,
    order_date DATE,
    customer_id VARCHAR,
    product VARCHAR,
    category VARCHAR,
    quantity INT,
    price FLOAT,
    revenue FLOAT
);

CREATE TABLE IF NOT EXISTS sales_insights (
    id SERIAL PRIMARY KEY,
    metric_name VARCHAR(100),
    metric_value TEXT,
    last_updated TIMESTAMP DEFAULT NOW()
);