import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

class Product:
    def __init__(self,product_id,product_name,quantity,cost_price,selling_price):
        self.id=product_id
        self.name=product_name
        self.quantity=quantity
        self.cost_price=cost_price
        self.selling_price=selling_price
    def display_product(self):
        print('Product id:',self.id)
        print('Product name:',self.name) 
        print('Product quantity:',self.quantity)
        print('Product cost price:',self.cost_price)
        print('Product selling price:',self.selling_price)   
class StockProduct(Product):

    def update_stock(self, quantity):
        self.quantity += quantity
        print("Stock updated successfully!")
        print("Available stock:", self.quantity) 
class Sale():
    def __init__(self,sale_id,product_id,quantity_sold,sale_date):
        self.id=sale_id
        self.pid=product_id
        self.quantitysold=quantity_sold
        self.date=sale_date
    def display_sale(self):
        print('Sale id:', self.id)
        print('Product id:',self.pid)
        print('Quantity sold:',self.quantitysold)
        print('Sale date:',self.date)
sales=[]
def record_sale():
    sale_id = input("Enter sale ID: ")
    product_id = input("Enter Product id: ")

    found = False

    for p in products:
        if p.id == product_id:
            print("Product found:", p.name)
            found = True
            break

    if found == True:
        quantity_sold = int(input("Enter Quantity sold: "))

        if 0 < quantity_sold <= p.quantity:
            sale_date = input("Enter the date (YYYY-MM-DD): ")

            s = Sale(sale_id, product_id, quantity_sold, sale_date)
            sales.append(s)

            p.update_stock(-quantity_sold)

            print("Sale recorded successfully!")

        else:
            print("Insufficient stock!")
            print("Available stock:", p.quantity)

    else:
        print("Product not found!")


products = []          
def add_product():
    product_id = input("Enter Product ID: ")

    for p in products:
        if p.id == product_id:
            print("Product ID already exists!")
            return

    product_name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    cost_price = float(input("Enter Cost Price: "))
    selling_price = float(input("Enter Selling Price: "))

    p = StockProduct(product_id, product_name, quantity, cost_price, selling_price)
    products.append(p)

    print("Product added successfully!")


p1 = StockProduct("101", "Laptop", 10,40000, 45000)
p2 = StockProduct("102", "Mouse", 50, 300, 500)
p3 = StockProduct("103", "Keyboard", 30, 600, 900)
p4 = StockProduct("104", "Monitor", 15, 8000, 10000)
products.append(p1)
products.append(p2)
products.append(p3)
products.append(p4)


def display_products_table():

    data = []

    for p in products:
        data.append({
            'Product ID': p.id,
            'Product Name': p.name,
            'Quantity': p.quantity,
            'Cost Price': p.cost_price,
            'Selling Price': p.selling_price
        })

    df = pd.DataFrame(data)

    print("\n----- Product Details -----")
    print(df.to_string(index=False))

def calculate_revenue_profit():

    total_revenue = 0
    total_cost = 0
    total_profit = 0

    for s in sales:

        for p in products:

            if s.pid == p.id:

                revenue = p.selling_price * s.quantitysold
                cost = p.cost_price * s.quantitysold
                profit = revenue - cost

                total_revenue += revenue
                total_cost += cost
                total_profit += profit

                print("\nProduct Name:", p.name)
                print("Quantity Sold:", s.quantitysold)
                print("Revenue:", revenue)
                print("Cost:", cost)
                print("Profit:", profit)

    print("\n----- Overall Sales Report -----")
    print("Total Revenue:", total_revenue)
    print("Total Cost:", total_cost)
    print("Total Profit:", total_profit)      


def sales_dataframe():

    data = []

    for s in sales:

        for p in products:

            if s.pid == p.id:

                revenue = p.selling_price * s.quantitysold
                cost = p.cost_price * s.quantitysold
                profit = revenue - cost

                data.append({
                    'Sale ID': s.id,
                    'Product Name': p.name,
                    'Quantity Sold': s.quantitysold,
                    'Revenue': revenue,
                    'Cost': cost,
                    'Profit': profit,
                    'Date': s.date
                })

    columns = [
        'Sale ID', 'Product Name', 'Quantity Sold',
        'Revenue', 'Cost', 'Profit', 'Date'
    ]

    df = pd.DataFrame(data, columns=columns)

    if df.empty:
        print("No sales recorded yet!")

    print("\n----- Sales DataFrame -----")
    print(df)

    return df

def product_sales_analysis():

    df = sales_dataframe()

    if df.empty:
        return

    product_sales = df.groupby('Product Name')['Quantity Sold'].sum()

    print("\n----- Product-wise Sales -----")
    print(product_sales)
# product_sales_analysis()
def best_selling_product():
    df = sales_dataframe()

    if df.empty:
        return

    product_sales = df.groupby('Product Name')['Quantity Sold'].sum()

    quantities = product_sales.to_numpy()

    max_index = np.argmax(quantities)

    best_product = product_sales.index[max_index]
    best_quantity = np.max(quantities)

    print("\n----- Best-Selling Product -----")
    print("Product:", best_product)
    print("Quantity Sold:", best_quantity)
# df = sales_dataframe()
# best_selling_product()
def monthly_sales_analysis():
    df = sales_dataframe()

    if df.empty:
        return

    df['Date'] = pd.to_datetime(df['Date'])

    df['Month'] = df['Date'].dt.month_name()

    monthly_sales = df.groupby('Month')['Revenue'].sum()

    print("\n----- Monthly Sales Analysis -----")
    print(monthly_sales)

def product_sales_graph():
    df = sales_dataframe()

    if df.empty:
        return

    product_sales = df.groupby('Product Name')['Quantity Sold'].sum()

    plt.bar(product_sales.index, product_sales.values)

    plt.title("Product-wise Sales")
    plt.xlabel("Product Name")
    plt.ylabel("Quantity Sold")

    plt.show()

def monthly_revenue_graph():
    df = sales_dataframe()

    if df.empty:
        return

    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month_name()

    monthly_sales = df.groupby('Month')['Revenue'].sum()

    plt.bar(monthly_sales.index, monthly_sales.values)

    plt.title("Monthly Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")

    plt.show()


def main_menu():

    while True:

        print("\n===== MINI SALES & PROFIT ANALYZER =====")
        print("1. Add Product")
        print("2. Display Products")
        print("3. Record Sale")
        print("4. Calculate Revenue and Profit")
        print("5. Product-wise Sales Analysis")
        print("6. Find Best-Selling Product")
        print("7. Monthly Sales Analysis")
        print("8. Product Sales Graph")
        print("9. Monthly Revenue Graph")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_product()

        elif choice == '2':
            display_products_table()

        elif choice == '3':
            record_sale()

        elif choice == '4':
            calculate_revenue_profit()

        elif choice == '5':
            product_sales_analysis()

        elif choice == '6':
            best_selling_product()

        elif choice == '7':
            monthly_sales_analysis()

        elif choice == '8':
            product_sales_graph()

        elif choice == '9':
            monthly_revenue_graph()

        elif choice == '10':
            print("Thank you for using Sales Analyzer!")
            break

        else:
            print("Invalid choice! Please try again.")


main_menu()


































