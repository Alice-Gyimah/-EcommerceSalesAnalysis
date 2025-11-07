import sqlite3
import pandas as pd
import numpy as np
import random

num_orders = 200

dates = pd.date_range(start='2023-01-01', end='2024-11-01').to_pydatetime()
order_dates = np.random.choice(dates, num_orders)
random.seed(42)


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
    print("Database created with 200 Synthetic e-commerce orders!")
    
    import sqlite3
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns

    conn = sqlite3.connect('ecom_data.db')
    query = """
    SELECT order_id, customer_id, order_date, region, product_category, sales_amount
    FROM ecom_orders
    WHERE status='Shipped'
    """
    df = pd.read_sql(query, conn)
    conn.close()

    #Data Cleaning
    df['order_date'] = pd.to_datetime(df['order_date'])

    #Adding quarter and month for seasonal analysis
    df['quarter'] = df['order_date'].dt.quarter.apply(lambda x: f'Q{x}')
    df['month'] = df['order_date'].dt.month

    #Aggregation
    #Total sales by region
    region_sales = df.groupby('region')['sales_amount'].sum().sort_values(ascending=False)
    print("Total Sales by Region:\n" , region_sales)
    #Top 5 customers by total spend
    top_customers = df.groupby('customer_id')['sales_amount'].sum().sort_values(ascending=False).head(5)
    print("\nTop 5 Customers by Spend:\n", top_customers)
    #Total sales by product category
    product_sales = df.groupby('product_category')['sales_amount'].sum()
    print("\nSales by Product Category:\n", product_sales)

    #Visualization
    #Bar Chart, Sales by Region
    plt.figure(figsize=(8,5))
    sns.barplot(x=region_sales.index, y=region_sales.values, palette='viridis')
    plt.title('Total Sales by Region')
    plt.ylabel('Sales Amount ($)')
    plt.show()
    plt.close()
    # Sales by Product Category
    plt.figure(figsize=(8,5))
    sns.barplot(x=product_sales.index, y=product_sales.values, palette='magma')
    plt.title('Sales by Product Category')
    plt.ylabel('Sales Amount ($)')
    plt.show()
    plt.close()
     #Line Chart, Monthly sales trend
    monthly_sales = df.groupby('month')['sales_amount'].sum()
    plt.figure(figsize=(10,5))
    sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o')
    plt.title('Monthly Sales Trend')
    plt.xlabel('Month')
    plt.ylabel('Sales Amount ($)')
    plt.show()
    plt.close()
