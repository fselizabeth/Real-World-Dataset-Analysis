# E-Commerce Sales Analysis

## Project Overview
This project performs real-world e-commerce sales data analysis using Python. It explores sales performance, identifies top-selling products, analyzes customer purchases, and studies monthly revenue trends.

## Dataset
- Dataset: Online Retail Dataset
- Source: UCI Machine Learning Repository
- Original records: 541,909
- Original columns: 8

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- OpenPyXL

## Data Cleaning
- Removed duplicate records.
- Handled missing values.
- Removed records with missing customer IDs and descriptions.
- Filtered non-positive quantities and unit prices.
- Created a Revenue column using Quantity × UnitPrice.

## Analysis Performed
- Total revenue calculation.
- Top 10 best-selling products.
- Top 10 products by revenue.
- Country-wise revenue analysis.
- Top 10 customer analysis.
- Monthly sales analysis.
- Average Order Value calculation.

## Visualizations
1. Top 10 Products by Revenue
2. Top 10 Countries by Revenue
3. Monthly Sales Trend
4. Top 10 Customers by Revenue
5. Top 10 Best-Selling Products
6. Correlation Heatmap

## Results
- Original records: 541,909
- Cleaned records: 392,692
- Calculated revenue: £8,887,208.89
- Average Order Value: £479.56
- Missing values after cleaning: 0
- Duplicate records after cleaning: 0

Note: Results are based on the filtered dataset after removing records with missing customer IDs and descriptions and non-positive quantities and prices.

## How to Run
1. Install the required libraries:
   `pip install -r requirements.txt`
2. Download the Online Retail dataset from the UCI Machine Learning Repository.
3. Place `Online Retail.xlsx` inside the `dataset` folder.
4. Run `main.py` using Python.

## Author
E-Commerce Sales Analysis Project – Internship Week 2