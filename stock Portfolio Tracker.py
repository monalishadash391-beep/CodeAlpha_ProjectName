# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 170,
    "MSFT": 420
}

total_investment = 0
result = ""

print("=== Stock Investment Tracker ===")

# Number of stocks user wants to enter
n = int(input("How many different stocks do you own? "))

for i in range(n):

    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity

        total_investment += investment

        output = (f"{stock}: "
                  f"{quantity} shares × "
                  f"${stock_prices[stock]} = "
                  f"${investment}")

        print(output)

        result += output + "\n"

    else:
        print("Stock not found!")

print("\nTotal Investment Value = $", total_investment)

result += f"\nTotal Investment Value = ${total_investment}"

# Optional: Save results in text file
file = open("stock_report.txt", "w")
file.write(result)
file.close()

print("Report saved in stock_report.txt")