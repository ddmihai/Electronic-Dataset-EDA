# Electronics Sales EDA

Exploratory Data Analysis (EDA) of an electronics sales dataset using Python.  
The goal of this project is to analyze sales performance, profitability, pricing trends, and product performance across multiple years.

---

## Project Objectives

This analysis aims to:

• Clean and prepare transactional sales data  
• Calculate business KPIs such as revenue, profit and profit margin  
• Identify top performing and underperforming products  
• Analyze price behaviour across products and time  
• Measure sales volatility across years  
• Visualize business insights using charts

---

## Dataset

The dataset contains transactional records for an electronics retailer.

Main columns include:

| Column | Description |
|------|------|
| Order Date | Date of transaction |
| Product Name | Product sold |
| Category | Product category |
| Sales | Revenue generated |
| Profit | Profit from transaction |
| Quantity | Units sold |

---

## Data Preparation

Several new analytical features were created:

• **Item Profit** = Profit / Quantity  
• **Item Price** = Sales / Quantity  
• **Month** extracted from Order Date  
• **Year** extracted from Order Date  
• **Profit Margin** = Profit / Sales  

These features allow deeper product level analysis.

---

## Key Business Metrics (KPIs)

The analysis calculates:

• Total Sales  
• Total Profit  
• Total Quantity Sold  
• Profit Margin  
• Average Product Price  

These metrics help evaluate overall business performance.

---

## Product Performance Analysis

The project identifies:

• Top 5 products by **profit**  
• Top 5 products by **sales**  
• Top 5 products by **quantity sold**  
• Top 5 products by **profit margin**  
• Top 5 products by **average price**

It also highlights **lower performing products** based on average profitability.

---

## Price Analysis

The analysis evaluates product pricing across transactions to identify inconsistencies and potential pricing anomalies.

For example, some products show **large price fluctuations**, suggesting possible synthetic or inconsistent data.

---

## Sales Volatility

Profit volatility is calculated for each year using **standard deviation**, helping identify years with unstable performance.

---

## Visualisations

The project generates several charts including:

• Monthly profit trends  
• Product profitability comparison  
• Price evolution for selected products  
• KPI dashboard style cards  
• Yearly volatility indicators

Visualisations are built using **Matplotlib**.

---

## Technologies Used

Python  
Pandas  
Matplotlib  
Jupyter Notebook

---
