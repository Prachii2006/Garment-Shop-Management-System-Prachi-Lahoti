
from backend.operations import create_sale

# Customer ID
customer_id = 1

# Products selected by customer
items = [
    {
        "product_id": 1,
        "quantity": 2
    },
    {
        "product_id": 4,
        "quantity": 1
    }
]

# Generate bill
try:
    bill = create_sale(customer_id, items)

    print("\n========== GARMENT SHOP BILL ==========")

    print("Bill Number:", bill["sale_id"])
    print("Customer ID:", bill["customer_id"])

    print("\n----------- BILL ITEMS -----------")

    for item in bill["items"]:
        print("Product:", item["product_name"])
        print("Quantity:", item["quantity"])
        print("Price: ₹", item["price"])
        print("Subtotal: ₹", item["subtotal"])
        print("---------------------------------")

    print("\nTotal Amount: ₹", bill["total_amount"])
    print("=================================")
    print("Bill Generated Successfully!")

except Exception as error:
    print("Billing Failed:", error)
