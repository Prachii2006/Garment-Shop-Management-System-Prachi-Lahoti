# Garment Shop Management System

## 1. Project Description
The Garment Shop Management System is a Python-based application developed using Streamlit and MySQL. It helps manage products, customers, inventory, sales, billing and reports.

## 2. Technologies Used
- Python
- MySQL
- Streamlit
- Pandas
- ReportLab

## 3. Main Features
- Dashboard with shop statistics
- Product Management (Add, View, Search, Update and Delete)
- Customer Management (Add, View, Search, Update and Delete)
- Inventory Management and Low Stock Alerts
- Sales and Billing
- Invoice Generation and PDF Download
- Sales History
- Best-Selling Products Report
- CSV Sales Report Export

## 4. Project Structure
```text
Garment_Shop_Management_System/
│
├── backend/
│   ├── __init__.py
│   ├── db.py
│   └── operations.py
│
├── app.py
├── database.sql
├── requirements.txt
├── README.md
└── ER_Diagram.png
```

## 5. Database Tables
- customers
- products
- sales
- sale_items

## 6. Installation and Execution
1. Install Python and MySQL.
2. Create the database using `database.sql`.
3. Configure the MySQL password in `backend/db.py`.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
streamlit run app.py
```

## 7. Project Objective
The objective is to simplify garment shop operations by maintaining product, customer, inventory and sales information in a centralized system.

## 8. Conclusion
The system provides a simple interface for managing garment shop activities and storing business records using Python, Streamlit and MySQL.