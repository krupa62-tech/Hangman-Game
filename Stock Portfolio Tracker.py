# Stock Portfolio Tracker

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

# Dictionary to store user's portfolio
portfolio = {}

# Reusable validation helper for integer input
def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Invalid number. Please enter an integer.")

# Ask user how many different stocks they want to add
num_stocks = get_positive_int("How many stocks do you want to add? ")

# Loop for stock input
for i in range(num_stocks):
    while True:
        stock_name = input("Enter stock name (AAPL, TSLA, GOOG, MSFT, AMZN): ").strip().upper()
        if stock_name in stock_prices:
            break
        print("Stock not found in price list! Please choose one of:", ", ".join(stock_prices.keys()))

    quantity = get_positive_int(f"Enter quantity of {stock_name}: ")
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

# Variable to store total investment value
total_investment = 0

print("\n----- Portfolio Summary -----")

# Calculate total investment
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock} - Quantity: {quantity}, Price: ${price}, Total: ${investment}")

# Display total investment
print("\nTotal Investment Value: $", total_investment)

# Save result in a text file
save_option = input("\nDo you want to save the result in a file? (yes/no): ").lower()

if save_option == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("----- Portfolio Summary -----\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity
            file.write(f"{stock} - Quantity: {quantity}, Price: ${price}, Total: ${investment}\n")

        file.write(f"\nTotal Investment Value: ${total_investment}")

    print("Portfolio saved successfully in 'portfolio.txt' file!")
else:
    print("File not saved.")
