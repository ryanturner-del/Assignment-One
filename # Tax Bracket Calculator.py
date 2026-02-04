# Tax Bracket Calculator

def tax_bracket(income):
    if income < 0:
        return "Invalid income", 0

    if income <= 50000:
        return "Low Income (10%)", 0.10
    elif income <= 100000:
        return "Medium Income (15%)", 0.15
    elif income <= 200000:
        return "High Income (25%)", 0.25
    else:
        return "Very High Income (35%)", 0.35


income = float(input("Enter your annual income: "))
bracket, rate = tax_bracket(income)

if bracket == "Invalid income":
    print(bracket)
else:
    estimated_tax = income * rate
    print(f"Your bracket: {bracket}. Estimated tax: {estimated_tax}")
