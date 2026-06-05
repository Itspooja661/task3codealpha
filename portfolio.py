# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:", stock_prices)
print("\nEnter stock details (type 'done' to finish)\n")

while True:
    stock_name = input("Enter stock name: ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available. Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
    except:
        print("Invalid quantity. Try again.")
        continue

    cost = stock_prices[stock_name] * quantity
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_investment += cost

    print(f"{stock_name} added. Cost: {cost}")

print("\n----- PORTFOLIO SUMMARY -----")
for stock, qty in portfolio.items():
    print(f"{stock} : {qty} shares -> ₹{stock_prices[stock]} each")

print(f"\nTOTAL INVESTMENT VALUE: ₹{total_investment}")

# ---------------- SAVE TO FILE ----------------

# Save as TXT file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    for stock, qty in portfolio.items():
        file.write(f"{stock}: {qty} shares -> ₹{stock_prices[stock]} each\n")
    file.write(f"\nTotal Investment: ₹{total_investment}\n")

# Save as CSV file
with open("portfolio.csv", "w") as file:
    file.write("Stock,Quantity,Price,Total\n")
    for stock, qty in portfolio.items():
        total = stock_prices[stock] * qty
        file.write(f"{stock},{qty},{stock_prices[stock]},{total}\n")
    file.write(f"\n,,,Total Investment,{total_investment}\n")

print("\nData saved in portfolio.txt and portfolio.csv")
