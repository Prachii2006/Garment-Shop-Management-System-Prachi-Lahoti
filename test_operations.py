
from backend.operations import check_stock

product_id = int(input("Enter Product ID: "))

product = check_stock(product_id)

print("\n========== PRODUCT STOCK DETAILS ==========\n")

if product:
    print("Product ID:", product["product_id"])
    print("Product Name:", product["product_name"])
    print("Available Stock:", product["stock_quantity"])

    if product["stock_quantity"] <= 10:
        print("Status: LOW STOCK - Reorder Required")
    else:
        print("Status: Stock Available")
else:
    print("Product not found.")
