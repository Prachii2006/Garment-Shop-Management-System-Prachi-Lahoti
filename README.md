## Project Folder Structure

The Garment Shop Management System is organized into separate modules to maintain code readability, reusability and easy maintenance.

```text
Garment_Shop_Management_System/
│
├── backend/
│   │
│   ├── __init__.py
│   │   └── Initializes the backend Python package.
│   │
│   ├── db.py
│   │   └── Handles MySQL database connectivity.
│   │       Loads database credentials from environment variables.
│   │
│   └── operations.py
│       └── Contains backend database operations and functions.
│           - Product CRUD operations
│           - Customer CRUD operations
│           - Inventory management
│           - Stock availability checking
│           - Sales and billing operations
│           - Sales history and report generation
│
├── screenshots/
│   ├── 01_Dashboard.png
│   ├── 02_Product_Management.png
│   ├── 03_Customer_Management.png
│   ├── 04_Inventory_Management.png
│   ├── 05_Sales_Billing.png
│   ├── 06_View_Bill_Invoice.png
│   ├── 07_Sales_Reports.png
│   └── 08_ER_Diagram.png
│       └── Contains screenshots of the application modules
│           and database design.
│
├── app.py
│   └── Main Streamlit application.
│       - Sidebar navigation
│       - Dashboard
│       - Product Management
│       - Customer Management
│       - Inventory Management
│       - Sales and Billing
│       - Invoice PDF generation
│       - Sales Reports
│
├── app_backup.py
│   └── Local backup of the original application file.
│       Not included in the GitHub repository.
│
├── database.sql
│   └── Contains SQL commands for database creation,
│       table definitions and initial database setup.
│
├── ER_Diagram.png
│   └── Visual representation of database tables,
│       primary keys, foreign keys and relationships.
│
├── README.md
│   └── Project overview, features, technologies,
│       installation instructions and documentation.
│
├── requirements.txt
│   └── Lists the Python packages required to run
│       the application.
│
├── .gitignore
│   └── Specifies files and folders excluded from Git.
│       For example: .env, .venv and Python cache files.
│
├── test_db.py
│   └── Tests MySQL database connectivity.
│
├── test_operations.py
│   └── Tests backend database operations.
│
├── test_billing.py
│   └── Tests sales and billing functionality.
│
├── test_sales.py
│   └── Tests sales-related operations.
│
└── test_report.py
    └── Tests sales reporting functionality.
```

### Description of Major Components

**1. Frontend – `app.py`**

Provides the interactive user interface using Streamlit. Users can access different modules through sidebar navigation.

**2. Backend – `backend/operations.py`**

Handles application operations such as adding, viewing, searching, updating and deleting products and customers. It also manages inventory, billing and reports.

**3. Database Connectivity – `backend/db.py`**

Establishes the connection between the Python application and MySQL database using configured credentials.

**4. Database – `database.sql`**

Defines the relational database structure and SQL commands required to initialize the database.

**5. Testing Files**

Separate test files are maintained to check database connectivity, backend operations, billing, sales and reporting functionality.

**6. Screenshots and Documentation**

The screenshots folder contains visual evidence of the application, while the ER diagram explains the database relationships.
