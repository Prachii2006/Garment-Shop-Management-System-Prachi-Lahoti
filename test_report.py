
from backend.operations import get_sales_report

report = get_sales_report()

print("\n========== GARMENT SHOP SALES REPORT ==========\n")

print("Total Bills:", report["total_bills"])
print("Total Revenue: ₹", report["total_revenue"])
print("Average Bill Amount: ₹", report["average_bill"])

print("\n==============================================")
