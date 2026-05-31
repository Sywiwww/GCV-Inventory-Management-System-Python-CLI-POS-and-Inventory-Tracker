# GCV-Inventory-Management-System-Python-CLI-POS-and-Inventory-Tracker
A Python-based Inventory Management System for retail stores featuring product management, sales transactions, inventory monitoring, receipt generation, and sales history tracking.

# GCV Inventory Management System

A command-line Inventory Management System developed in Python for retail store operations. The system allows administrators to manage products, monitor inventory levels, record sales transactions, generate receipts, and track sales history.

## Features

### Product Management
- Add new products
- Update product information
- Delete products
- Restock inventory
- Product ID and barcode generation
- Supplier information tracking
- Expiration date tracking

### Sales Transactions
- Record sales transactions
- Automatic stock deduction
- Receipt generation
- Receipt auto-save
- Sales history tracking
- Change calculation

### Inventory Monitoring
- Low stock alerts
- Out-of-stock alerts
- Total inventory value calculation
- Inventory status monitoring

### Search Function
- Search products by Product ID
- Search products by Product Name

### Reporting
- Product list export to text file
- Sales history export to text file
- Receipt saving to text files

### Security
- Admin login system
- Password protection
- Auto-lock after multiple failed login attempts

## Technologies Used

- Python 3
- Built-in Python Libraries
  - os
  - datetime
  - random
  - string
  - time
  - subprocess
  - platform
  - getpass

## Project Structure

```
gcvInventory/
│
├── Receipts/
│   └── receipt files
│
├── Products/
│   └── product reports
│
├── SalesHistory/
│   └── sales history reports
│
└── inventory.py
```

## Default Login

Username:
```
admin
```

Password:
```
1234
```

## How to Run

1. Install Python 3.
2. Download or clone the repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python inventory.py
```

## Sample Features Demonstrated

- Product creation and management
- Inventory monitoring
- Sales processing
- Receipt generation
- Sales history tracking
- Report generation

## Authors

GCV Inventory System

- Gamier
- Celis
- Verceles

## License

This project is intended for educational and academic purposes.
