import sqlite3
import pandas as pd
import numpy as np

num_orders = 200

dates = pd.date_range(start='2023-01-01', end='2024-11-01').to_pydatetime()
order_dates = np.random.choice(dates, num_orders)


data = []
for i in range(1, num_orders+1):
    data.append({
        'order_id': i,
        'customer_id': np.random.randint(1, 50),
        'order_date' : order_dates[i-1],
        'region' : np.random.choice(['North', 'South', 'East', 'West']),
        'product_category' : np.random.choice(['Electronics', 'Clothing', 'Home', 'Books']),
        'sales_amount' : round(np.random.uniform(20,2000), 2),
        'status' : np.random.choice(['Shipped','Cancelled', 'Pending'], p=[0.7, 0.2, 0.1])
    })

    df = pd.DataFrame(data)
    conn = sqlite3.connect('ecom_data.db')
    df.to_sql('ecom_orders', conn, if_exists='replace', index=False)
    conn.close()
    print("Database created with 200 Synthetic e-commerce orders (offline-ready)!")
    

