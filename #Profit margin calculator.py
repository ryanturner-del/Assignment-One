#Profit Margin Calc

revenue = float(input("Enter the total revenue: "))
cost = float(input("Enter the total cost: "))


if revenue < 0:
    print("Revenue cannot be less than 0")
elif cost < 0:
    print("Cost cannot be less than 0")
else:
    profit = revenue - cost
    margin = (profit / revenue) * 100

    print(f"Profit: ${profit:.2f}")
    print(f"Profit Margin: {margin:.2f}%")