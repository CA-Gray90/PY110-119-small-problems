# You have sales data for different months and products. Use zip() to find the
# total sales for each month across all products.

def display_sales_summary(products, jan, feb, mar):
    sales_totals = [sum(sales) for sales in zip(jan, feb, mar)]

    for idx, product in enumerate(products):
        print(f'{product}: Total sales: {sales_totals[idx]}')
    
    highest_total = max(sales_totals)

    print('Product with highest total sales: '
          f'{products[sales_totals.index(highest_total)]}')

jan_sales = [100, 150, 200, 120]
feb_sales = [110, 160, 180, 130]
mar_sales = [120, 140, 220, 125]
products = ['Widget A', 'Widget B', 'Widget C', 'Widget D']

display_sales_summary(products, jan_sales, feb_sales, mar_sales)

# Your tasks:
# 1. Calculate total sales per month using zip()
# 2. Find which product had the highest total sales across all months
# 3. Create a summary showing each product's sales progression