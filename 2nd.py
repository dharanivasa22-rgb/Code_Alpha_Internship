# Stock Portfolio Tracker
# Step 1: Hardcoded dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}
# Step 2: Variable to store total investment
total_investment = 0
# Step 3: Ask user how many different stocks they want to enter
num_stocks = int(input("How many different stocks do you own? : "))
# Step 4: Loop to take stock details
for i in range(num_stocks):
    print(f"\nStock {i+1}")
    stock_name = input("Enter Stock Name : (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()
    quantity = int(input("Enter Quantity: "))
    # Check if stock exists in dictionary
    if stock_name in stock_prices:
        investment = stock_prices[stock_name] * quantity
        total_investment += investment
        print("Price per Share:", stock_prices[stock_name])
        print("Investment Value:", investment)
    else:
        print("Stock not found in dictionary!")
# Step 5: Display total investment
print("\n-----------------------------")
print("Total Investment =", total_investment)
print("-----------------------------")
# Step 6 (Optional): Save result to a text file
file = open("portfolio.txt", "w")
file.write("Total Investment = $" + str(total_investment))
file.close()
print("Result saved successfully in portfolio.txt")