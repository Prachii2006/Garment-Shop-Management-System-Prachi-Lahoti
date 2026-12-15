
from backend.operations import get_sales_history

sales = get_sales_history()

print("\n========== GARMENT SHOP SALES HISTORY ==========\n")

if sales:
    for sale in sales:
        print("Bill Number:", sale["sale_id"])
        print("Customer Name:", sale["customer_name"])
        print("Sale Date:", sale["sale_date"])
        print("Total Amount: ₹", sale["total_amount"])
        print("---------------------------------------")
else:
    print("No sales records found.")
