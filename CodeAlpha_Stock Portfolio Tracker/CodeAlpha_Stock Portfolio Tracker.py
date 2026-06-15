# Stock Portfolio Tracker

stocks = {
    "TCS": 3500,
    "INFY": 1500,
    "RELIANCE": 2800,
    "HDFC": 1700,
    "WIPRO": 550,
    "ICICIBANK": 1200,
    "SBI": 850,
    "AXISBANK": 1100,
    "LT": 3800,
    "MARUTI": 12500,
    "TATAMOTORS": 950,
    "BAJAJFINSV": 1800,
    "HINDUNILVR": 2600,
    "ITC": 450,
    "ADANIPORTS": 1400,
    "SUNPHARMA": 1700,
    "BHARTIARTL": 1600,
    "NTPC": 380,
    "POWERGRID": 340,
    "TATASTEEL": 180
}

portfolio_value = 0

print("Available Stocks:")
for stock, price in stocks.items():
    print(f"{stock}: ₹{price}")

n = int(input("\nEnter number of stocks you own: "))

for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stocks:
        value = stocks[stock_name] * quantity
        portfolio_value += value

        print(f"Value of {stock_name}: ₹{value}")
    else:
        print("Stock not found!")

print("\nTotal Portfolio Value: ₹", portfolio_value)