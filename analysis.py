import pandas as pd
df = pd.read_csv('data.csv')


# 1. Date string to DateTime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Add profit per item
df['Item Profit'] = df['Profit'] / df['Quantity']
df['Item Price'] = df['Sales'] / df['Quantity']
df['Month'] = df['Order Date'].dt.to_period('M')
df['Year'] = df['Order Date'].dt.year
df['Profit Margin'] = df['Profit'] / df['Sales']


# grouping
# Groups
month_group = df.groupby(['Month', 'Product Name']).agg({
    'Profit': 'sum',
    'Sales': 'sum',
    'Quantity': 'sum'
}).reset_index()

year_group = df.groupby(['Year', 'Product Name']).agg({ 
    'Profit': 'sum',
    'Sales': 'sum',
    'Quantity': 'sum'
}).reset_index()

product_group_year = df.groupby(['Product Name', 'Year']).agg({
    'Profit': 'sum',
    'Sales': 'sum',
    'Quantity': 'sum'
}).reset_index()

product_group_month = df.groupby(['Product Name', 'Month']).agg({
    'Profit': 'sum',
    'Sales': 'sum',
    'Quantity': 'sum'
}).reset_index()

category_group = df.groupby(['Category', 'Product Name']).agg({
    'Profit': 'sum',
    'Sales': 'sum',
    'Quantity': 'sum'
}).reset_index()



# KPIs totals
TOTAL_SALES = df['Sales'].sum()
TOTAL_PROFIT = df['Profit'].sum()
TOTAL_VOLUME = df['Quantity'].sum()
profit_margin = TOTAL_PROFIT / TOTAL_SALES
avg_price = TOTAL_SALES / TOTAL_VOLUME

# Yearly profits and sales per year
year_2022 = df[df['Year'] == 2022]
year_2022_profit = year_2022['Profit'].sum()
year_2022_sales = year_2022['Sales'].sum()

year_2023 = df[df['Year'] == 2023]
year_2023_profit = year_2023['Profit'].sum()
year_2023_sales = year_2023['Sales'].sum()

year_2024 = df[df['Year'] == 2024]
year_2024_profit = year_2024['Profit'].sum()
year_2024_sales = year_2024['Sales'].sum()


# volatility per year
year_2022_volatility = year_2022['Profit'].std()
year_2023_volatility = year_2023['Profit'].std()
year_2024_volatility = year_2024['Profit'].std()




# Top 5 products by profit
top_5_products_profit = df.groupby(['Product Name'])['Profit'].sum().sort_values(ascending=False).head(5).reset_index()
# Top 5 products by sales
top_5_products_sales = df.groupby(['Product Name'])['Sales'].sum().sort_values(ascending=False).head(5).reset_index()
# Top 5 products by quantity sold
top_5_products_quantity = df.groupby(['Product Name'])['Quantity'].sum().sort_values(ascending=False).head(5).reset_index()
# Top 5 products by profit margin
top_5_products_margin = df.groupby(['Product Name'])['Profit Margin'].mean().sort_values(ascending=False).head(5).reset_index()
# Top 5 products by price
top_5_products_price = df.groupby(['Product Name'])['Item Price'].mean().sort_values(ascending=False).head(5).reset_index()
# Top 5 products by volatility
top_5_products_volatility = df.groupby(['Product Name'])['Profit'].std().sort_values(ascending=False).head(5).reset_index()


# price evolution of 'Mouse' and 'Keyboard' over time
mouse_price_evolution = df[df['Product Name'] == 'Mouse'].groupby('Month')['Item Price'].mean().reset_index()
keyboard_price_evolution = df[df['Product Name'] == 'Keyboard'].groupby('Month')['Item Price'].mean().reset_index()

# lower performing products
lower_performing_products = df.groupby('Product Name')['Profit'].mean().sort_values(ascending=True).head(5).reset_index()