# Credit Score Calculator

score = int(input("Enter your credit score (300-850): "))

if score < 300 or score > 850:
    print("Invalid credit score. Please enter a score between 300 and 850.")
else:
    if score >= 800:
        rating = "Excellent"
        message = "You qualify for the best interest rates."
    elif score >= 740:
        rating = "Very Good"
        message = "You qualify for very good interest rates."
    elif score >= 670:
        rating = "Good"
        message = "Good, Moderate Interest Rates"
    elif score >= 580:
        rating = "Fair"
        message = "High Interest Rates"
    else:
        rating = "Poor"
        message = "Very High Interest Rates"

    print(rating)
    print(message)
