import streamlit as st
import pandas as pd
from io import BytesIO

from backend.operations import (
    get_products,
    get_customers,
    get_inventory,
    get_sales_report,
    get_low_stock,
    add_product,
    search_product,
    update_product,
    delete_product,
    add_customer,
    search_customer,
    update_customer,
    delete_customer,
    create_sale,
    get_bill_details,
    get_sales_history,
    get_best_selling_products,
)
from backend.db import get_connection

st.set_page_config(
    page_title="Garment Shop Management",
    page_icon="👕",
    layout="wide",
)

st.title("👕 Garment Shop Management System")
st.caption("Manage products, customers, inventory, billing and sales reports.")

# Sidebar navigation
menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Product Management",
        "Customer Management",
        "Inventory Management",
        "Sales & Billing",
        "View Bill / Invoice",
        "Sales Reports",
    ],
)

# -------------------- DASHBOARD --------------------
if menu == "Dashboard":
    st.header("Shop Dashboard")

    products = get_products()
    customers = get_customers()
    inventory = get_inventory()
    report = get_sales_report()
    low_stock = get_low_stock()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Products", len(products))
    col2.metric("Total Customers", len(customers))
    col3.metric(
        "Total Stock",
        sum(int(p["stock_quantity"]) for p in inventory) if inventory else 0,
    )
    col4.metric("Total Revenue", f"₹{report['total_revenue']}")

    st.divider()
    st.subheader("⚠️ Low Stock Alerts")
    if low_stock:
        st.dataframe(low_stock, use_container_width=True, hide_index=True)
    else:
        st.success("All products have sufficient stock!")

    st.subheader("📦 Available Products")
    if products:
        st.dataframe(products, use_container_width=True, hide_index=True)
    else:
        st.info("No products available.")

# -------------------- PRODUCT MANAGEMENT --------------------
elif menu == "Product Management":
    st.header("📦 Product Management")

    add_tab, view_tab, search_tab, update_tab, delete_tab = st.tabs(
        ["Add Product", "View Products", "Search Products", "Update Product", "Delete Product"]
    )

    with add_tab:
        st.subheader("➕ Add New Product")
        with st.form("add_product_form"):
            product_name = st.text_input("Product Name")
            category = st.selectbox(
                "Category",
                ["Shirt", "T-Shirt", "Jeans", "Kurti", "Trouser", "Winter Wear", "Other"],
            )
            size = st.selectbox(
                "Size", ["S", "M", "L", "XL", "XXL", "30", "32", "34", "36"]
            )
            color = st.text_input("Color")
            price = st.number_input("Price (₹)", min_value=0.0, step=50.0)
            stock = st.number_input("Stock Quantity", min_value=0, step=1)
            submitted = st.form_submit_button("Add Product")

        if submitted:
            if product_name.strip() and color.strip() and price > 0:
                try:
                    add_product(
                        product_name.strip(), category, size, color.strip(), price, int(stock)
                    )
                    st.success("Product added successfully!")
                    st.rerun()
                except Exception as error:
                    st.error(f"Unable to add product: {error}")
            else:
                st.warning("Enter product name, color and a price greater than zero.")

    with view_tab:
        st.subheader("📋 All Products")
        products = get_products()
        if products:
            st.dataframe(products, use_container_width=True, hide_index=True)
        else:
            st.info("No products available.")

    with search_tab:
        st.subheader("🔍 Search Products")
        keyword = st.text_input("Enter Product Name or Category", key="product_search")
        if st.button("Search Product"):
            if keyword.strip():
                results = search_product(keyword.strip())
                if results:
                    st.success(f"{len(results)} matching product(s) found.")
                    st.dataframe(results, use_container_width=True, hide_index=True)
                else:
                    st.warning("No matching products found.")
            else:
                st.warning("Please enter a product name or category.")

    with update_tab:
        st.subheader("✏️ Update Product")
        products = get_products()
        if products:
            product_options = {
                f"{p['product_id']} - {p['product_name']}": p["product_id"]
                for p in products
            }
            selected = st.selectbox("Select Product", list(product_options.keys()))
            product_id = product_options[selected]
            new_price = st.number_input(
                "New Price (₹)", min_value=0.01, value=100.0, step=50.0,
                key="update_product_price",
            )
            new_stock = st.number_input(
                "New Stock Quantity", min_value=0, step=1, key="update_product_stock"
            )
            if st.button("Update Product"):
                try:
                    update_product(product_id, new_price, int(new_stock))
                    st.success("Product updated successfully!")
                    st.rerun()
                except Exception as error:
                    st.error(f"Unable to update product: {error}")
        else:
            st.info("No products available to update.")

    with delete_tab:
        st.subheader("🗑️ Delete Product")
        products = get_products()
        if products:
            product_options = {
                f"{p['product_id']} - {p['product_name']}": p["product_id"]
                for p in products
            }
            selected = st.selectbox(
                "Select Product to Delete",
                list(product_options.keys()),
                key="delete_product_select",
            )
            if st.button("Delete Product"):
                try:
                    delete_product(product_options[selected])
                    st.success("Product deleted successfully!")
                    st.rerun()
                except Exception as error:
                    if "1451" in str(error):
                        st.warning(
                            "This product is already used in a bill. It cannot be deleted "
                            "because sales history must be preserved."
                        )
                    else:
                        st.error(f"Unable to delete product: {error}")
        else:
            st.info("No products available to delete.")

# -------------------- CUSTOMER MANAGEMENT --------------------
elif menu == "Customer Management":
    st.header("👥 Customer Management")

    add_tab, view_tab, search_tab, update_tab, delete_tab = st.tabs(
        ["Add Customer", "View Customers", "Search Customers", "Update Customer", "Delete Customer"]
    )

    with add_tab:
        st.subheader("➕ Add New Customer")
        with st.form("add_customer_form"):
            customer_name = st.text_input("Customer Name")
            phone = st.text_input("Phone Number")
            email = st.text_input("Email Address")
            address = st.text_input("Address")
            submitted = st.form_submit_button("Add Customer")

        if submitted:
            if customer_name.strip() and phone.strip():
                try:
                    add_customer(
                        customer_name.strip(), phone.strip(), email.strip(), address.strip()
                    )
                    st.success("Customer added successfully!")
                    st.rerun()
                except Exception as error:
                    st.error(f"Unable to add customer: {error}")
            else:
                st.warning("Please enter customer name and phone number.")

    with view_tab:
        st.subheader("📋 All Customers")
        customers = get_customers()
        if customers:
            st.dataframe(customers, use_container_width=True, hide_index=True)
        else:
            st.info("No customers registered yet.")

    with search_tab:
        st.subheader("🔍 Search Customers")
        keyword = st.text_input(
            "Enter Customer Name or Phone Number", key="customer_search"
        )
        if st.button("Search Customer"):
            if keyword.strip():
                results = search_customer(keyword.strip())
                if results:
                    st.success(f"{len(results)} customer(s) found.")
                    st.dataframe(results, use_container_width=True, hide_index=True)
                else:
                    st.warning("No matching customers found.")
            else:
                st.warning("Please enter a name or phone number.")

    with update_tab:
        st.subheader("✏️ Update Customer")
        customers = get_customers()
        if customers:
            customer_options = {
                f"{c['customer_name']} (ID: {c['customer_id']})": c["customer_id"]
                for c in customers
            }
            selected = st.selectbox(
                "Select Customer", list(customer_options.keys()),
                key="update_customer_select",
            )
            phone = st.text_input("New Phone Number", key="update_customer_phone")
            email = st.text_input("New Email", key="update_customer_email")
            address = st.text_input("New Address", key="update_customer_address")
            if st.button("Update Customer"):
                if phone.strip() and email.strip() and address.strip():
                    try:
                        update_customer(customer_options[selected], phone.strip(), email.strip(), address.strip())
                        st.success("Customer updated successfully!")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Unable to update customer: {error}")
                else:
                    st.warning("Please fill in all fields.")
        else:
            st.info("No customers available.")

    with delete_tab:
        st.subheader("🗑️ Delete Customer")
        customers = get_customers()
        if customers:
            customer_options = {
                f"{c['customer_name']} (ID: {c['customer_id']})": c["customer_id"]
                for c in customers
            }
            selected = st.selectbox(
                "Select Customer to Delete",
                list(customer_options.keys()),
                key="delete_customer_select",
            )
            if st.button("Delete Customer"):
                try:
                    delete_customer(customer_options[selected])
                    st.success("Customer deleted successfully!")
                    st.rerun()
                except Exception as error:
                    if "1451" in str(error):
                        st.warning(
                            "This customer is already linked to a bill. The customer "
                            "cannot be deleted because sales history must be preserved."
                        )
                    else:
                        st.error(f"Unable to delete customer: {error}")
        else:
            st.info("No customers available.")

# -------------------- INVENTORY MANAGEMENT --------------------
elif menu == "Inventory Management":
    st.header("📦 Inventory Management")
    st.subheader("Complete Stock Details")
    inventory = get_inventory()
    if inventory:
        st.dataframe(inventory, use_container_width=True, hide_index=True)
    else:
        st.info("No inventory records available.")

    st.divider()
    st.subheader("⚠️ Low Stock Alert")
    low_stock_products = get_low_stock(threshold=10)
    if low_stock_products:
        st.warning("Some products have low stock!")
        st.dataframe(low_stock_products, use_container_width=True, hide_index=True)
    else:
        st.success("All products have sufficient stock.")

# -------------------- SALES AND BILLING --------------------
elif menu == "Sales & Billing":
    st.header("🧾 Sales & Billing")
    customers = get_customers()
    products = get_products()

    if customers and products:
        customer_options = {
            f"{c['customer_name']} (ID: {c['customer_id']})": c["customer_id"]
            for c in customers
        }
        product_options = {
            f"{p['product_name']} - {p['size']} - ₹{p['price']} "
            f"(Stock: {p['stock_quantity']})": p["product_id"]
            for p in products if int(p["stock_quantity"]) > 0
        }

        if product_options:
            with st.form("billing_form"):
                st.subheader("Customer Details")
                selected_customer = st.selectbox(
                    "Select Customer", list(customer_options.keys())
                )
                st.subheader("Garment Details")
                selected_product = st.selectbox(
                    "Select Garment", list(product_options.keys())
                )
                quantity = st.number_input("Enter Quantity", min_value=1, step=1)
                submitted = st.form_submit_button("Generate Bill")

            if submitted:
                customer_id = customer_options[selected_customer]
                product_id = product_options[selected_product]
                selected_product_data = next(
                    p for p in products if p["product_id"] == product_id
                )
                if int(quantity) > int(selected_product_data["stock_quantity"]):
                    st.error("Not enough stock available!")
                else:
                    try:
                        sale_id = create_sale(
                            customer_id,
                            [{"product_id": product_id, "quantity": int(quantity)}],
                        )
                        st.success(f"Bill generated successfully! Sale ID: {sale_id}")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Billing failed: {error}")
        else:
            st.warning("No products are currently available in stock.")
    else:
        st.warning("Please add at least one customer and one product first.")

# -------------------- VIEW BILL / INVOICE --------------------
elif menu == "View Bill / Invoice":
    st.header("🧾 View Bill / Invoice")
    connection = None
    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            """
            SELECT sale_id, sale_date, total_amount
            FROM sales
            ORDER BY sale_id DESC
            """
        )
        bills = cursor.fetchall()
        cursor.close()

        if bills:
            bill_options = {
                f"Bill #{b['sale_id']} - ₹{b['total_amount']}": b["sale_id"]
                for b in bills
            }
            selected_bill = st.selectbox("Select Bill", list(bill_options.keys()))
            sale_id = bill_options[selected_bill]
            bill_details = get_bill_details(sale_id)

            if bill_details:
                first_item = bill_details[0]
                st.subheader(f"Garment Shop Invoice #{sale_id}")
                st.write("**Customer Name:**", first_item["customer_name"])
                st.write("**Phone:**", first_item["phone"])
                st.write("**Email:**", first_item["email"])
                st.write("**Bill Date:**", first_item["sale_date"])
                st.divider()
                st.subheader("Purchased Products")
                invoice_rows = [
                    {
                        "Product": item["product_name"],
                        "Category": item["category"],
                        "Size": item["size"],
                        "Color": item["color"],
                        "Quantity": item["quantity"],
                        "Price": item["price"],
                        "Subtotal": item["subtotal"],
                    }
                    for item in bill_details
                ]
                st.dataframe(invoice_rows, use_container_width=True, hide_index=True)
                st.divider()
                st.subheader(f"Total Amount: ₹{first_item['total_amount']}")

                # Create downloadable PDF invoice
                from reportlab.lib import colors
                from reportlab.lib.pagesizes import A4
                from reportlab.platypus import (
                    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
                )
                from reportlab.lib.styles import getSampleStyleSheet

                pdf_buffer = BytesIO()
                pdf = SimpleDocTemplate(pdf_buffer, pagesize=A4)
                styles = getSampleStyleSheet()
                elements = [
                    Paragraph("GARMENT SHOP INVOICE", styles["Title"]),
                    Spacer(1, 20),
                    Paragraph(f"Bill ID: {sale_id}", styles["Normal"]),
                    Paragraph(f"Customer: {first_item['customer_name']}", styles["Normal"]),
                    Paragraph(f"Phone: {first_item['phone']}", styles["Normal"]),
                    Paragraph(f"Date: {first_item['sale_date']}", styles["Normal"]),
                    Spacer(1, 20),
                ]
                table_data = [["Product", "Size", "Qty", "Price", "Subtotal"]]
                for item in bill_details:
                    table_data.append([
                        item["product_name"],
                        item["size"],
                        item["quantity"],
                        f"Rs. {item['price']}",
                        f"Rs. {item['subtotal']}",
                    ])
                bill_table = Table(table_data)
                bill_table.setStyle(
                    TableStyle([
                        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                        ("GRID", (0, 0), (-1, -1), 1, colors.black),
                        ("PADDING", (0, 0), (-1, -1), 8),
                        ("ALIGN", (2, 1), (-1, -1), "CENTER"),
                    ])
                )
                elements.extend([
                    bill_table,
                    Spacer(1, 20),
                    Paragraph(
                        f"Total Amount: Rs. {first_item['total_amount']}",
                        styles["Heading2"],
                    ),
                ])
                pdf.build(elements)
                st.download_button(
                    label="📄 Download Invoice PDF",
                    data=pdf_buffer.getvalue(),
                    file_name=f"Garment_Shop_Bill_{sale_id}.pdf",
                    mime="application/pdf",
                )
            else:
                st.warning("No details found for this bill.")
        else:
            st.info("No bills available.")
    except Exception as error:
        st.error(f"Unable to display bill: {error}")
    finally:
        if connection is not None and connection.is_connected():
            connection.close()

# -------------------- SALES REPORTS --------------------
elif menu == "Sales Reports":
    st.header("📊 Sales Reports")

    report = get_sales_report()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Bills", report["total_bills"])
    col2.metric("Total Revenue", f"₹{report['total_revenue']}")
    col3.metric("Average Bill", f"₹{report['average_bill']}")

    st.divider()
    st.subheader("📋 Sales History")
    sales_history = get_sales_history()
    if sales_history:
        st.success(f"Total Records: {len(sales_history)}")
        st.dataframe(sales_history, use_container_width=True, hide_index=True)

        sales_df = pd.DataFrame(sales_history)
        csv_data = sales_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Sales Report (CSV)",
            data=csv_data,
            file_name="Garment_Shop_Sales_Report.csv",
            mime="text/csv",
        )
    else:
        st.info("No sales records available.")

    st.divider()
    st.subheader("🏆 Best-Selling Products")
    best_selling = get_best_selling_products()
    if best_selling:
        st.dataframe(best_selling, use_container_width=True, hide_index=True)
    else:
        st.info("No product sales available yet.")
