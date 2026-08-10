# Hardcoded stock prices
stock_prices = {
    "AAPL":180,
    "TSLA":350,
    "MSFT":320,
    "GOOG":140,
    "AMZN":135
}
portfolio ={}
total_value =0
print("Welcome to the portfolio tracker!")
print("Available stocks:",",".join(stock_prices.keys()))

while True:
    stock=input("Enter stock symbol(or 'done' to finish): ").upper()
    if stock=="DONE":
        break
    if stock not in stock_prices:
        print("Stock not available .Try again.")
        continue

    qty=int(input(f"Enter quantity of {stock}: "))
    portfolio[stock]=portfolio.get(stock,0)+qty

    #Calculate total investment
    print("\nYour portfolio Summary:")
    for stock,qty in portfolio.items():
        value=stock_prices[stock]*qty
        total_value += value
        print(f"{stock}:{qty} shares ->4{value}")

    print("\nTotal Investment Values:$,total_values")

    #optional :Save to file
    save=input("Do you want to save portfolio to file?(yes/no): ").lower()
    if save=="yes":
        with open("porfolio.txt","w") as f:
            f.write("Portfolio Summary:\n")
            for stock,qty in portfolio.items():
                value=stock_prices[stock] *qty
                f.write(f"{stock}: {qty} shares->${value}\n")
            f.write(f"\nTotal Investment Value:${total_value}\n")
        print("Portfolio saved to portfolio.txt")
                  
    
    