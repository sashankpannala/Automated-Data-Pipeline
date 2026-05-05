from sqlalchemy import create_engine, text
from config import DB_URL

engine = create_engine(DB_URL)

def load_data(df):
    with engine.begin() as conn:
        for _, row in df.iterrows():
            query = text("""
                INSERT INTO sales (
                    order_id, order_date, customer_id, product,
                    category, quantity, price, revenue
                )
                VALUES (
                    :order_id, :order_date, :customer_id, :product,
                    :category, :quantity, :price, :revenue
                )
                ON CONFLICT (order_id)
                DO UPDATE SET
                    order_date = EXCLUDED.order_date,
                    customer_id = EXCLUDED.customer_id,
                    product = EXCLUDED.product,
                    category = EXCLUDED.category,
                    quantity = EXCLUDED.quantity,
                    price = EXCLUDED.price,
                    revenue = EXCLUDED.revenue;
            """)

            conn.execute(query, row.to_dict())