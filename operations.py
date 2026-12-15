
from backend.db import get_connection


# ==================================================
# 1. PRODUCT MANAGEMENT
# ==================================================

# Add Product
def add_product(name, category, size, color, price, stock):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO products
    (product_name, category, size, color, price, stock_quantity)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (name, category, size, color, price, stock)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


# View All Products
def get_products():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products


# Search Product
def search_product(keyword):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM products
    WHERE product_name LIKE %s OR category LIKE %s
    """

    search_value = "%" + keyword + "%"
    cursor.execute(query, (search_value, search_value))

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products


# Update Product
def update_product(product_id, price, stock):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE products
    SET price = %s, stock_quantity = %s
    WHERE product_id = %s
    """

    cursor.execute(query, (price, stock, product_id))
    connection.commit()

    cursor.close()
    connection.close()


# Delete Product
def delete_product(product_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM products WHERE product_id = %s",
        (product_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()


# ==================================================
# 2. CUSTOMER MANAGEMENT
# ==================================================

# Add Customer
def add_customer(name, phone, email, address):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO customers
    (customer_name, phone, email, address)
    VALUES (%s, %s, %s, %s)
    """

    values = (name, phone, email, address)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


# View All Customers
def get_customers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()

    cursor.close()
    connection.close()

    return customers


# Search Customer
def search_customer(keyword):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM customers
    WHERE customer_name LIKE %s OR phone LIKE %s
    """

    search_value = "%" + keyword + "%"
    cursor.execute(query, (search_value, search_value))

    customers = cursor.fetchall()

    cursor.close()
    connection.close()

    return customers


# Update Customer
def update_customer(customer_id, phone, email, address):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE customers
    SET phone = %s, email = %s, address = %s
    WHERE customer_id = %s
    """

    cursor.execute(
        query,
        (phone, email, address, customer_id)
    )

    connection.commit()

    cursor.close()
    connection.close()


# Delete Customer
def delete_customer(customer_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM customers WHERE customer_id = %s",
        (customer_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()


# ==================================================
# 3. INVENTORY MANAGEMENT
# ==================================================

# View Complete Inventory
def get_inventory():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT
        product_id,
        product_name,
        category,
        size,
        color,
        price,
        stock_quantity
    FROM products
    ORDER BY product_name
    """

    cursor.execute(query)
    inventory = cursor.fetchall()

    cursor.close()
    connection.close()

    return inventory


# Check Low Stock Products
def get_low_stock(threshold=10):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT *
    FROM products
    WHERE stock_quantity <= %s
    ORDER BY stock_quantity ASC
    """

    cursor.execute(query, (threshold,))
    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return products


# Check Stock of a Specific Product
def check_stock(product_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT product_id, product_name, stock_quantity
    FROM products
    WHERE product_id = %s
    """

    cursor.execute(query, (product_id,))
    product = cursor.fetchone()

    cursor.close()
    connection.close()

    return product

# =====================================
# SALES AND BILLING MANAGEMENT
# =====================================

def create_sale(customer_id, items):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        connection.start_transaction()

        # Check customer
        cursor.execute(
            "SELECT customer_id FROM customers WHERE customer_id = %s",
            (customer_id,)
        )

        if not cursor.fetchone():
            raise ValueError("Customer not found.")

        total_amount = 0
        sale_items = []

        # Validate products and calculate total
        for item in items:
            product_id = item["product_id"]
            quantity = item["quantity"]

            if quantity <= 0:
                raise ValueError("Invalid quantity.")

            cursor.execute(
                """
                SELECT product_id, product_name, price, stock_quantity
                FROM products
                WHERE product_id = %s
                FOR UPDATE
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if not product:
                raise ValueError("Product not found.")

            if product["stock_quantity"] < quantity:
                raise ValueError(
                    f"Insufficient stock for {product['product_name']}"
                )

            price = product["price"]
            subtotal = price * quantity
            total_amount += subtotal

            sale_items.append({
                "product_id": product_id,
                "product_name": product["product_name"],
                "quantity": quantity,
                "price": price,
                "subtotal": subtotal
            })

        if not sale_items:
            raise ValueError("No products selected.")

        # Save sale
        cursor.execute(
            """
            INSERT INTO sales (customer_id, total_amount)
            VALUES (%s, %s)
            """,
            (customer_id, total_amount)
        )

        sale_id = cursor.lastrowid

        # Save items and reduce stock
        for item in sale_items:
            cursor.execute(
                """
                INSERT INTO sale_items
                (sale_id, product_id, quantity, price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    sale_id,
                    item["product_id"],
                    item["quantity"],
                    item["price"],
                    item["subtotal"]
                )
            )

            cursor.execute(
                """
                UPDATE products
                SET stock_quantity = stock_quantity - %s
                WHERE product_id = %s
                """,
                (item["quantity"], item["product_id"])
            )

        connection.commit()

        return {
            "sale_id": sale_id,
            "customer_id": customer_id,
            "total_amount": total_amount,
            "items": sale_items
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

# =====================================
# 5. SALES HISTORY
# =====================================

def get_sales_history():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT
        sales.sale_id,
        customers.customer_name,
        sales.sale_date,
        sales.total_amount
    FROM sales
    JOIN customers
    ON sales.customer_id = customers.customer_id
    ORDER BY sales.sale_id DESC
    """

    cursor.execute(query)
    sales = cursor.fetchall()

    cursor.close()
    connection.close()

    return sales

# =====================================
# 6. SALES REPORT
# =====================================

def get_sales_report():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT
        COUNT(sale_id) AS total_bills,
        COALESCE(SUM(total_amount), 0) AS total_revenue,
        COALESCE(AVG(total_amount), 0) AS average_bill
    FROM sales
    """

    cursor.execute(query)
    report = cursor.fetchone()

    cursor.close()
    connection.close()

    return report


# =====================================
# GET BILL DETAILS
# =====================================

def get_bill_details(sale_id):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            s.sale_id,
            s.sale_date,
            s.total_amount,
            c.customer_name,
            c.phone,
            c.email,
            p.product_name,
            p.category,
            p.size,
            p.color,
            si.quantity,
            si.price,
            si.subtotal
        FROM sales s
        JOIN customers c
            ON s.customer_id = c.customer_id
        JOIN sale_items si
            ON s.sale_id = si.sale_id
        JOIN products p
            ON si.product_id = p.product_id
        WHERE s.sale_id = %s
    """

    cursor.execute(query, (sale_id,))
    bill_details = cursor.fetchall()

    cursor.close()
    connection.close()

    return bill_details

# =====================================
# BEST SELLING PRODUCTS
# =====================================

def get_best_selling_products():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            p.product_name,
            SUM(si.quantity) AS total_sold,
            SUM(si.subtotal) AS total_revenue
        FROM sale_items si
        JOIN products p
            ON si.product_id = p.product_id
        GROUP BY p.product_id, p.product_name
        ORDER BY total_sold DESC
    """

    cursor.execute(query)
    result = cursor.fetchall()

    cursor.close()
    connection.close()

    return result