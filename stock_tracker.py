# Stock Tracker - Datheon Task 2

stock_prices = {
    "AAPL": 180,
    "GOOGL": 140,
    "MSFT": 330,
    "TSLA": 250,
    "AMZN": 145
}

print("=== STOCK PORTFOLIO TRACKER ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

portfolio = {}
total_investment = 0

while True:
    symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper().strip()
    
    if symbol == "DONE":
        break
    
    if symbol not in stock_prices:
        print("This stock is not available. Try again.")
        continue
    
    try:
        quantity = int(input(f"Enter quantity for {symbol}: "))
    except ValueError:
        print("Please enter a number only.")
        continue
    
    price = stock_prices[symbol]
    value = price * quantity
    
    portfolio[symbol] = portfolio.get(symbol, 0) + quantity
    total_investment += value
    
    print(f"Added {quantity} shares of {symbol} = ${value}")

print("\n=== YOUR PORTFOLIO SUMMARY ===")
for symbol, qty in portfolio.items():
    price = stock_prices[symbol]
    value = price * qty
    print(f"{symbol}: {qty} shares x ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

if total_investment > 1000:
    print("Your portfolio is growing well!")
else:
    print("Keep investing to grow your portfolio!")
