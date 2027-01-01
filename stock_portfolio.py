print("Welcome to Stock Portfolio Tracker")

stocks = []

stock_count = int(input("How many stocks do you want to add? "))

for i in range(stock_count):

    print("\nEnter Stock Details")

    stock_name = input("Enter stock name: ")

    quantity = int(input("Enter stock quantity: "))

    price = float(input("Enter purchase price: "))

    total = quantity * price

    stock = {
        "name": stock_name,
        "quantity": quantity,
        "price": price,
        "total": total
    }

    stocks.append(stock)

print("\n----- MY STOCK PORTFOLIO -----")

grand_total = 0
for stock in stocks:

    print("\nStock Name:", stock["name"])
    print("Quantity:", stock["quantity"])
    print("Purchase Price:", stock["price"])
    print("Total Investment:", stock["total"])

    grand_total = grand_total + stock["total"]

print("\nGrand Total Investment:", grand_total)

print("\nThank you!")