stocks = {"AAPL": 180, "TSLA": 250, "GOOG": 150}

total = 0

while True:
    stock = input("Enter stock name (or quit): ").upper()

    if stock == "QUIT":
        break

    qty = int(input("Enter quantity: "))

    if stock in stocks:
        total += stocks[stock] * qty

print("Total Investment Value: $", total)