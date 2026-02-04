# Fishing product category matcher
# This script matches fishing product descriptions to their respective categories.

product = input("What is the product's name? ").strip().lower()

if product.startswith("fishing rod") or product.startswith("fishing reel"):
    category = "High Margin Fishing Gear (Rods & Reels)"
elif product in ("tackle box", "fishing lures", "fishing line"):
    category = "Medium Margin Fishing Accessories"
elif product in ("bait", "ice"):
    category = "Low Margin Fishing Bait & Ice"
else:
    category = "Uncategorized - Review Needed"

print(f"Product: {product} | Category: {category}")
