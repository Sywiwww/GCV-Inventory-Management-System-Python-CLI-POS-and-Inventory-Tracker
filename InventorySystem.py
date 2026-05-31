"""
=========================================================
 GCV INVENTORY MANAGEMENT SYSTEM (FINAL FULL VERSION)
 Pure Python | CLI POS | No JSON | Complete Features
=========================================================
"""

from ctypes.wintypes import SHORT
import os
import random
import string
import time
from datetime import datetime
from getpass import getpass
import sys

# =========================================================
# DESIGN 
# =========================================================\

# COLORS
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

def print_box(text, mode=SHORT):
    lines = text.split('\n')

    if mode == "long":
        width = 120
    elif mode == "short":
        width = 60
    else:
        width = max(len(line) for line in lines) + 4  # auto mode fallback

    print("┌" + "─" * (width - 2) + "┐")

    for line in lines:
        print("│" + YELLOW + line.center(width - 2) + RESET + "│")

    print("└" + "─" * (width - 2) + "┘")

# SUCCESS BOX (NEW)
def print_box_success(text, mode=SHORT):
    lines = text.split('\n')

    if mode == "long":
        width = 120
    elif mode == "short":
        width = 60
    else:
        width = max(len(line) for line in lines) + 4  # auto mode fallback

    print("┌" + "─" * (width - 2) + "┐")

    for line in lines:
        print("│" + GREEN + line.center(width - 2) + RESET + "│")

    print("└" + "─" * (width - 2) + "┘")


#Error Box
def print_box_error(text, mode=SHORT):
    lines = text.split('\n')

    if mode == "long":
        width = 120
    elif mode == "short":
        width = 60
    else:
        width = max(len(line) for line in lines) + 4  # auto mode fallback

    print("┌" + "─" * (width - 2) + "┐")
    for line in lines:
        print("│" + RED + line.center(width - 2) + RESET + "│")
    print("└" + "─" * (width - 2) + "┘")


def print_header():
    clear()
    print()


    print(CYAN + r"  ____  _______     __  ____        _    _               ")
    print(CYAN + r" / ___|/ ____\ \   / / | __ )  __ _| | _(_)_ __   __ _  ")
    print(CYAN + r"| |  _| |     \ \ / /  |  _ \ / _` | |/ / | '_ \ / _` | ")
    print(CYAN + r"| |_| | |___   \ V /   | |_) | (_| |   <| | | | | (_| | ")
    print(CYAN + r" \____|\____|   \_/    |____/ \__,_|_|\_\_|_| |_|\__, | ")
    print(CYAN + r" ___                      _                         |___/ ")
    print(CYAN + r"|_ _|_ ____   _____ _ __ | |_ ___  _ __ _   _              ")
    print(CYAN + r" | || '_ \ \ / / _ \ '_ \| __/ _ \| '__| | | |             ")
    print(CYAN + r" | || | | \ V /  __/ | | | || (_) | |  | |_| |             ")
    print(CYAN + r"|___|_| |_|\_/ \___|_| |_|\__\___/|_|   \__, |             ")
    print(CYAN + r"                                         |___/              " + RESET)

    
# =========================================================
# Y/N CONFIRMATION
# =========================================================
def confirm_yn(message):
    while True:
        ans = input(f"{message} (Y/N): ").strip().upper()

        if ans == "Y":
            return True
        elif ans == "N":
            return False
        else:
            print(RED + "[ INVALID INPUT. ENTER Y OR N ONLY ]" + RESET)
# =========================================================
# EXPIRATION CHECK
# =========================================================

def is_expired(exp):
    try:
        # =========================
        # NO EXPIRY CASE
        # =========================
        if exp == "00":
            return False

        parts = exp.split("-")

        # =========================
        # MONTH ONLY EXPIRY (YYYY-MM-00)
        # =========================
        if len(parts) == 3 and parts[2] == "00":
            exp_date = datetime.strptime(f"{parts[0]}-{parts[1]}", "%Y-%m")
            current_month = datetime.now().replace(day=1)
            return exp_date < current_month

        # =========================
        # FULL DATE EXPIRY (YYYY-MM-DD)
        # =========================
        exp_date = datetime.strptime(exp, "%Y-%m-%d")
        return exp_date.date() < datetime.now().date()

    except ValueError:
        return False

# =========================================================
# MEMORY STORAGE
# =========================================================

products = []
sales_history = []

# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = r"C:\Users\SyrilCelis\Desktop\gcvInventory"

RECEIPT_FOLDER = os.path.join(BASE_DIR, "Receipts")
PRODUCT_FOLDER = os.path.join(BASE_DIR, "Products")
SALES_FOLDER = os.path.join(BASE_DIR, "SalesHistory")
INVENTORY_FOLDER = os.path.join(BASE_DIR, "Inventory")

os.makedirs(INVENTORY_FOLDER, exist_ok=True)
os.makedirs(RECEIPT_FOLDER, exist_ok=True)
os.makedirs(PRODUCT_FOLDER, exist_ok=True)
os.makedirs(SALES_FOLDER, exist_ok=True)



# =========================================================
# UI HELPERS
# =========================================================

def Separator(n=60, char="="):
    print(char * n)

def center(text, width=60):
    return text.center(width)

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nPress Enter to continue...")

def safe_input(prompt):
    val = input(prompt).strip()
    if val.lower() == "cancel":
        print_box_success("Operation cancelled.", mode="short")
        time.sleep(1)
        return None
    return val

# =========================================================
# GENERATORS
# =========================================================

def barcode():
    return "BC" + "".join(random.choices(string.digits, k=6))

def receipt_id():
    return "RCPT-" + "".join(random.choices(string.digits, k=5))

# =========================================================
# DATE VALIDATION
# =========================================================

def validate_date_loop():
    while True:
        print("NOTE: write 00 if day not indicated")
        exp = safe_input("Expiration (YYYY-MM-DD or 00): ")

        if exp is None:
            return None

        if exp == "00":
            return "00"

        parts = exp.split("-")

        # CASE 1: YYYY-MM-00 (no day)
        if len(parts) == 3 and parts[2] == "00":
            try:
                exp_date = datetime.strptime(parts[0] + "-" + parts[1], "%Y-%m")

                # check if past month
                if exp_date < datetime.now().replace(day=1):
                    print_box_error("Expiration cannot be in the past.", mode="short")
                    continue

                return exp
            except:
                print_box_error("Invalid month/year format.", mode="short")
                continue

        # CASE 2: full YYYY-MM-DD
        try:
            exp_date = datetime.strptime(exp, "%Y-%m-%d")

            # prevent past date
            if exp_date.date() < datetime.now().date():
                print_box_error("Expiration cannot be in the past.", mode="short")
                continue

            return exp

        except ValueError:
            print_box_error("Invalid format. Use YYYY-MM-DD or YYYY-MM-00", mode="short")

# =========================================================
# RECEIPT SYSTEM
# =========================================================

def save_receipt(content):
    filename = os.path.join(
        RECEIPT_FOLDER,
        f"receipt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)


    return filename

# =========================================================
# LOGIN
# =========================================================

ADMIN_USER = "admin"
ADMIN_PASS = "1234"

def login():
    attempts = 3

    while attempts > 0:
        clear()
        print_header()
        print_box("LOGIN", mode="short")
        

        u = input("Username: ")
        p = getpass("Password: ")

        if u == ADMIN_USER and p == ADMIN_PASS:
            print_box_success("LOGIN SUCCESSFUL", mode="short")
            time.sleep(1)
            return True

        attempts -= 1
        print_box_error(f"Wrong credentials. Attempts left: {attempts}", mode="short")
        pause()

    print_box_error("SYSTEM LOCKED", mode="short")
    return False

# =========================================================
# ADD PRODUCT
# =========================================================

def add_product():
    clear()
    print_box("ADD NEW PRODUCT", mode="short")
    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")

    # =========================
    # PRODUCT ID VALIDATION
    # =========================
    while True:
        pid = safe_input("Product ID: ")

        if pid is None:
            return

        pid = pid.strip().upper()

        # EMPTY CHECK
        if pid == "":
            print_box_error("PRODUCT ID CANNOT BE EMPTY", mode="short")
            continue

        # DUPLICATE CHECK
        if any(p["product_id"].upper() == pid for p in products):
            print_box_error("PRODUCT ID ALREADY EXISTS", mode="short")
            continue

        break

    # =========================
    # PRODUCT NAME VALIDATION
    # =========================
    while True:
        name = safe_input("Name: ")

        if name is None:
            return

        name = name.strip()

        # EMPTY CHECK
        if name == "":
            print_box_error("PRODUCT NAME CANNOT BE EMPTY", mode="short")
            continue

        break

    category = safe_input("Category: ")
    if category is None: return

    supplier = safe_input("Supplier: ")
    if supplier is None: return

    exp = validate_date_loop()
    if exp is None: return

    # =========================
    # PRICE VALIDATION
    # =========================
    while True:
        price_input = safe_input("Price: ")
        if price_input is None:
            return
        try:
            price = round(float(price_input), 2)
            if price <= 0:
                print_box_error("Price cannot be negative or zero.", mode="short")
                continue
            break
        except ValueError:
            print_box_error("Invalid price. Enter a number (e.g. 10 or 10.50)", mode="short")

    # =========================
    # STOCK VALIDATION
    # =========================
    while True:
        stock_input = safe_input("Stock: ")
        if stock_input is None:
            return
        try:
            stock = int(stock_input)
            if stock < 0:
                print_box_error("Stock cannot be negative.", mode="short")
                continue
            break
        except ValueError:
            print_box_error("Invalid stock. Enter a whole number (e.g. 5)", mode="short")

    # =========================
    # CONFIRMATION
    # =========================
    print("\n--- PRODUCT SUMMARY ---")
    print(f"ID        : {pid.upper()}")
    print(f"Name      : {name}")
    print(f"Category  : {category}")
    print(f"Supplier  : {supplier}")
    print(f"Expiry    : {exp}")
    print(f"Price     : {price}")
    print(f"Stock     : {stock}")

    if not confirm_yn("\nAdd this product?"):
        print_box_error("PRODUCT NOT ADDED", mode="short")
        pause()
        return

    # =========================
    # SAVE PRODUCT
    # =========================
    products.append({
        "product_id": pid.upper(),
        "barcode": barcode(),
        "name": name,
        "category": category,
        "supplier": supplier,
        "expiration": exp,
        "price": price,
        "stock": stock
    })

    print_box_success("PRODUCT ADDED SUCCESSFULLY", mode="short")
    pause()
# =========================================================
# VIEW PRODUCTS
# =========================================================

def view_products():
    clear()
    print_box("PRODUCT LIST", mode="long")

    if not products:
        print_box_error("No products found", mode="long")
        pause()
        return

    print(f"{'ID':15}{'NAME':30}{'CATEGORY':25}{'PRICE':15}{'STOCK':15}{'EXPIRY'}")
    print("-" * 120)

    for p in sorted(products, key=lambda x: x["product_id"]):

        # 🔴 BLOCK EXPIRED PRODUCTS
        if is_expired(p["expiration"]):
            continue

        # ❌ HIDE OUT OF STOCK PRODUCTS (NEW)
        if p["stock"] == 0:
            continue

        # 📦 CHECK EXPIRING SOON (30 days)
        expiring_soon = False

        try:
            if p["expiration"] != "00":
                exp_date = datetime.strptime(p["expiration"], "%Y-%m-%d")
                days_left = (exp_date.date() - datetime.now().date()).days
                if days_left <= 30:
                    expiring_soon = True
        except:
            pass

        name_display = p["name"][:28]
        expiry_display = p["expiration"]

        if expiring_soon:
            name_display = "⚠ " + name_display
            expiry_display = "⚠ " + expiry_display

        print(
            f"{p['product_id']:15}"
            f"{name_display:30}"
            f"{p['category'][:23]:25}"
            f"{p['price']:<15}"
            f"{p['stock']:<15}"
            f"{str(expiry_display):<20}"
        )

    Separator(120, "-")

    choice = confirm_yn("Print product list to file?")

    if choice:

        filename = os.path.join(
            PRODUCT_FOLDER,
            f"product_list_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )

        with open(filename, "w", encoding="utf-8") as f:

            f.write(center("PRODUCT LIST", 120) + "\n")
            f.write("=" * 120 + "\n\n")

            f.write(f"{'ID':15}{'NAME':30}{'CATEGORY':25}{'PRICE':15}{'STOCK':15}{'EXPIRY'}\n")
            f.write("-" * 120 + "\n")

            for p in sorted(products, key=lambda x: x["product_id"]):

                #  HIDE EXPIRED
                if is_expired(p["expiration"]):
                    continue

                # HIDE OUT OF STOCK (NEW)
                if p["stock"] == 0:
                    continue

                expiring_soon = False

                try:
                    if p["expiration"] != "00":
                        exp_date = datetime.strptime(p["expiration"], "%Y-%m-%d")
                        days_left = (exp_date.date() - datetime.now().date()).days
                        if days_left <= 30:
                            expiring_soon = True
                except:
                    pass

                name_display = p["name"][:28]
                expiry_display = p["expiration"]

                if expiring_soon:
                    name_display = "⚠ " + name_display
                    expiry_display = "⚠ " + expiry_display

                f.write(
                    f"{p['product_id']:15}"
                    f"{name_display:30}"
                    f"{p['category'][:23]:25}"
                    f"{p['price']:<15}"
                    f"{p['stock']:<15}"
                    f"{str(expiry_display):<20}"+"\n"
                )

            f.write("-" * 120 + "\n")

        print_box_success("PRODUCT LIST SAVED SUCCESSFULLY", mode="long")
        print(GREEN + f"\nSaved to:\n{filename}" + RESET)

    pause()
# =========================================================
# UPDATE PRODUCT
# =========================================================

def update_product():
    clear()
    print_box("UPDATE PRODUCT", mode="short")
    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="short")
        pause()
        return
    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")

    

    pid = safe_input("Enter Product ID: ")
    if pid is None:
        return

    pid = pid.upper()

    for p in products:
        if p["product_id"] == pid:

            print("\nLeave blank to keep current value")

            # =========================
            # TEXT FIELDS
            # =========================
            name = safe_input(f"Name [{p['name']}]: ")
            if name is None:
                return

            category = safe_input(f"Category [{p['category']}]: ")
            if category is None:
                return

            supplier = safe_input(f"Supplier [{p['supplier']}]: ")
            if supplier is None:
                return

            # =========================
            # EXPIRATION (VALIDATION RESTORED)
            # =========================
            exp = safe_input(f"Expiration [{p['expiration']}]: ")
            if exp is None:
                return

            valid_exp = p["expiration"]  # default keep old value

            if exp:
                try:
                    if exp == "00":
                        valid_exp = "00"
                    else:
                        date_obj = datetime.strptime(exp, "%Y-%m-%d")

                        if date_obj.date() < datetime.now().date():
                            print_box_error("INVALID EXPIRATION (PAST DATE IGNORED)", mode="short")
                        else:
                            valid_exp = exp
                except:
                    print_box_error("INVALID DATE FORMAT (IGNORED)", mode="short")

            # =========================
            # PRICE (VALIDATION RESTORED)
            # =========================
            price_input = safe_input(f"Price [{p['price']}]: ")
            if price_input is None:
                return

            valid_price = p["price"]

            if price_input:
                try:
                    new_price = float(price_input)
                    if new_price > 0:
                        valid_price = new_price
                    else:
                        print_box_error("PRICE MUST BE > 0 (IGNORED)", mode="short")
                except:
                    print_box_error("INVALID PRICE INPUT (IGNORED)", mode="short")

            # =========================
            # STOCK (VALIDATION RESTORED)
            # =========================
            stock_input = safe_input(f"Stock [{p['stock']}]: ")
            if stock_input is None:
                return

            valid_stock = p["stock"]

            if stock_input:
                try:
                    new_stock = int(stock_input)
                    if new_stock >= 0:
                        valid_stock = new_stock
                    else:
                        print_box_error("STOCK CANNOT BE NEGATIVE (IGNORED)", mode="short")
                except:
                    print_box_error("INVALID STOCK INPUT (IGNORED)", mode="short")

            # =========================
            # CONFIRMATION
            # =========================
            print("\nReview changes before saving:")

            print(f"Name: {name if name else p['name']}")
            print(f"Category: {category if category else p['category']}")
            print(f"Supplier: {supplier if supplier else p['supplier']}")
            print(f"Expiration: {valid_exp}")
            print(f"Price: {valid_price}")
            print(f"Stock: {valid_stock}")

            if not confirm_yn("\nDo you want to update this product?"):
                print_box_error("UPDATE CANCELLED - NO CHANGES SAVED", mode="short")
                pause()
                return

            # =========================
            # APPLY FINAL UPDATES
            # =========================
            if name:
                p["name"] = name
            if category:
                p["category"] = category
            if supplier:
                p["supplier"] = supplier

            p["expiration"] = valid_exp
            p["price"] = valid_price
            p["stock"] = valid_stock

            print_box_success("PRODUCT UPDATED SUCCESSFULLY", mode="short")
            pause()
            return

    print_box_error("PRODUCT NOT FOUND", mode="short")
    pause()
# =========================================================
# DELETE PRODUCT
# =========================================================

def delete_product():
    clear()
    print_box("DELETE PRODUCT", mode="short")

    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="short")
        pause()
        return

    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")

    pid = safe_input("Enter Product ID: ")
    if pid is None:
        return

    pid = pid.upper()

    for p in products:
        if p["product_id"] == pid:

            # =========================
            # STRICT CONFIRMATION (FIXED)
            # =========================
            if not confirm_yn(f"Delete {p['name']}?"):
                print_box_success("DELETION CANCELLED", mode="short")
                pause()
                return

            products.remove(p)
            print_box_success("PRODUCT DELETED SUCCESSFULLY", mode="short")

            pause()
            return

    print_box_error("PRODUCT NOT FOUND", mode="short")
    pause()
# =========================================================
# RESTOCK
# =========================================================

def restock_product():
    clear()
    print_box("RESTOCK PRODUCT", mode="short")

    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="short")
        pause()
        return
    
    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")

    pid = safe_input("Enter Product ID: ")
    if pid is None:
        return

    pid = pid.upper()

    for p in products:
        if p["product_id"] == pid:

            # =========================
            # SHOW CURRENT STOCK
            # =========================
            print(f"\nProduct: {p['name']}")
            print(f"Current Stock: {p['stock']}")

            # =========================
            # QUANTITY INPUT + VALIDATION
            # =========================
            while True:
                qty_input = safe_input("\nAdd stock: ")
                if qty_input is None:
                    return

                try:
                    qty = int(qty_input)

                    if qty <= 0:
                        print_box_error("Stock must be greater than 0", mode="short")
                        continue

                except:
                    print_box_error("Invalid input. Numbers only.", mode="short")
                    continue

                break

            # =========================
            # PREVIEW AFTER STOCK
            # =========================
            new_stock = p["stock"] + qty

            print("\n--- STOCK UPDATE PREVIEW ---")
            print(f"Current Stock : {p['stock']}")
            print(f"Added Stock   : {qty}")
            print(f"New Stock     : {new_stock}")

            # =========================
            # CONFIRMATION
            # =========================
            if not confirm_yn("\nConfirm restock?"):
                print_box_error("RESTOCK CANCELLED", mode="short")
                pause()
                return

            # =========================
            # APPLY UPDATE
            # =========================
            p["stock"] = new_stock

            print_box_success("PRODUCT RESTOCKED SUCCESSFULLY", mode="short")
            pause()
            return

    print_box_error("PRODUCT NOT FOUND", mode="short")
    pause()
# =========================================================
# SALES TRANSACTION
# =========================================================

def sales():

    clear()
    print_box("SALES TRANSACTION", mode="short")
    
    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="short")
        pause()
        return

    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")

    # =========================
    # SAFE INPUT - PRODUCT ID
    # =========================
    pid = safe_input("Product ID: ")
    if pid is None:
        return

    pid = pid.upper()

    for p in products:

        if p["product_id"] == pid:

            if p["stock"] == 0:
                print(f"\nProduct : {p['name']}")
                print_box_error("NO STOCK", mode="short")
                pause()
                return

            print(f"\nProduct : {p['name']}")
            print(f"Price   : {p['price']}")
            print(f"Stock   : {p['stock']}")

            # =========================
            # QUANTITY VALIDATION
            # =========================
            while True:
                qty_input = safe_input("\nQuantity: ")
                if qty_input is None:
                    return

                try:
                    qty = int(qty_input)

                    if qty <= 0:
                        print_box_error("Quantity must be greater than 0", mode="short")
                        continue

                    if qty > p["stock"]:
                        print_box_error("Not enough stock", mode="short")
                        continue

                    break

                except:
                    print_box_error("Invalid quantity. Numbers only.", mode="short")

            total = round(qty * p["price"], 2)

            # =========================
            # FINAL CONFIRMATION (NEW)
            # =========================
            print("\n--- TRANSACTION SUMMARY ---")
            print(f"Product : {p['name']}")
            print(f"Quantity: {qty}")
            print(f"Total   : {total}")

            if not confirm_yn("Confirm purchase?"):
                print_box_error("TRANSACTION CANCELLED", mode="short")
                pause()
                return

            # =========================
            # CASH VALIDATION
            # =========================
            while True:
                cash_input = safe_input("Cash: ")
                if cash_input is None:
                    return

                try:
                    cash = round(float(cash_input), 2)
                except:
                    print_box_error("Invalid cash input", mode="short")
                    continue

                if cash < total:
                    print_box_error(f"Insufficient cash (Need {total - cash:.2f} more)", mode="short")

                    if not confirm_yn("Do you want to re-enter cash?"):
                        print_box_error("TRANSACTION CANCELLED", mode="short")
                        pause()
                        return

                    continue

                break

            print("\nTransacting.....")
            time.sleep(2)

            p["stock"] -= qty
            change = round(cash - total, 2)

            rid = receipt_id()
            date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            sales_history.append({
                "receipt": rid,
                "date": date,
                "product": p["name"],
                "quantity": qty,
                "total": total
            })

            clear()

            # =========================
            # RECEIPT COLOR BOX (GREEN SUCCESS)
            # =========================
            receipt = f"""
============================================================
              GCV BAKING INVENTORY SYSTEM
============================================================

Receipt No : {rid}
Date       : {date}

------------------------------------------------------------
ITEM                     QTY        PRICE         TOTAL
------------------------------------------------------------

{p['name'][:20]:25}{qty:<10}{p['price']:<14}{total}

------------------------------------------------------------

Subtotal : {total:.2f}
Cash     : {cash:.2f}
Change   : {change:.2f}

============================================================
                 TRANSACTION SUCCESSFUL
============================================================
"""

            print(receipt)

            file = save_receipt(receipt)
            print(GREEN + f"\nReceipt Saved: {file}" + RESET)

            # =========================
            # TOTAL SALES BOX (NEW)
            # =========================
            print_box_success(f"TOTAL SALE: {total}", mode="short")

            pause()
            return

    print_box_error("PRODUCT NOT FOUND", mode="short")
    pause()
# =========================================================
# SEARCH
# =========================================================

def search_product():
    clear()

    print_box("SEARCH PRODUCTS", mode="long")

    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="long")
        pause()
        return

    print("[ TYPE 'cancel' TO GO BACK TO MENU ]")


    # =========================
    # SAFE INPUT ADDED
    # =========================
    key = safe_input("Search Product ID or Name: ")
    if key is None:
        return

    key = key.lower().strip()

    found = []

    for p in products:
        if is_expired(p["expiration"]):
            continue

        if key in p["product_id"].lower() or key in p["name"].lower():
            found.append(p)

    if len(found) == 0:
        print_box_error("NO PRODUCTS FOUND", mode="long")
        pause()
        return

    print(f"\n{'ID':15}{'NAME':30}{'CATEGORY':25}{'PRICE':15}{'STOCK':15}")
    print("-" * 100)

    for p in sorted(found, key=lambda x: x["product_id"]):
        print(
            f"{p['product_id']:15}"
            f"{p['name'][:28]:30}"
            f"{p['category'][:23]:25}"
            f"{p['price']:<15}"
            f"{p['stock']:<15}"
        )

    print("-" * 100)

    # (OPTIONAL IMPROVEMENT)
    pause()
    return
# =========================================================
# INVENTORY MONITOR (UPDATED TABLE)
# =========================================================

def inventory_monitor():
    clear()
    print_box("INVENTORY MONITOR", mode="long")

    if not products:
        print_box_error("NO PRODUCTS FOUND", mode="long")
        pause()
        return

    print(f"{'ID':8}{'NAME':25}{'CATEGORY':20}{'SUPPLIER':20}{'EXPIRY':20}{'PRICE':12}{'STOCK':8}{'STATUS'}")
    Separator(120, "-")

    for p in sorted(products, key=lambda x: x["product_id"]):

        is_exp = is_expired(p["expiration"])

        expiring_soon = False

        try:
            if p["expiration"] != "00" and not is_exp:
                exp_date = datetime.strptime(p["expiration"], "%Y-%m-%d")
                days_left = (exp_date.date() - datetime.now().date()).days
                if days_left <= 30:
                    expiring_soon = True
        except:
            pass

        # =========================
        # STATUS WITH COLOR
        # =========================
        status = "OK"
        status_color = GREEN

        if p["stock"] == 0:
            status = "OUT"
            status_color = RED
        elif p["stock"] <= 5:
            status = "LOW"
            status_color = YELLOW

        expiry_display = p["expiration"]

        if is_exp:
            expiry_display = "🔴" + expiry_display
        elif expiring_soon:
            expiry_display = "⚠ " + expiry_display

        print(
            f"{p['product_id']:<8}"
            f"{p['name'][:24]:<25}"
            f"{p['category'][:19]:<20}"
            f"{p['supplier'][:19]:<20}"
            f"{str(expiry_display):<20}"
            f"{p['price']:<12.2f}"
            f"{p['stock']:<8}"
            f"{status_color}{status}{RESET}"
        )

    total_value = sum(p["price"] * p["stock"] for p in products)

    print("=" * 120)
    print("TOTAL VALUE:", f"{total_value:.2f}")
    print("=" * 120)

    # ==============================
    # PRINT OPTION
    # ==============================
    choice = input("\nPrint inventory report to file? (y/n): ").lower()

    if choice == "y":

        filename = os.path.join(
            INVENTORY_FOLDER,
            f"inventory_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )

        with open(filename, "w", encoding="utf-8") as f:

            f.write(center("GCV BAKING INVENTORY REPORT", 120) + "\n")
            f.write("=" * 120 + "\n\n")

            f.write(
                f"{'ID':8}"
                f"{'NAME':25}"
                f"{'CATEGORY':20}"
                f"{'SUPPLIER':20}"
                f"{'EXPIRY':20}"
                f"{'PRICE':12}"
                f"{'STOCK':8}"
                f"{'STATUS'}\n"
            )

            f.write("-" * 120 + "\n")

            for p in sorted(products, key=lambda x: x["product_id"]):

                is_exp = is_expired(p["expiration"])

                status = "OK"

                if p["stock"] == 0:
                    status = "OUT"
                elif p["stock"] <= 5:
                    status = "LOW"

                expiry_display = p["expiration"]

                if is_exp:
                    expiry_display = "EXPIRED"

                f.write(
                    f"{p['product_id']:<8}"
                    f"{p['name'][:24]:<25}"
                    f"{p['category'][:19]:<20}"
                    f"{p['supplier'][:19]:<20}"
                    f"{str(expiry_display):<20}"
                    f"{p['price']:<12.2f}"
                    f"{p['stock']:<8}"
                    f"{status}\n"
                )

            # =========================
            # FOOTER
            # =========================
            f.write("\n")
            f.write("=" * 120 + "\n")
            f.write(f"TOTAL VALUE : {total_value:.2f}\n")
            f.write("=" * 120 + "\n")

        print(GREEN + f"\nInventory saved to:\n{filename}" + RESET)

    pause()
# =========================================================
# SALES HISTORY
# =========================================================

def view_sales_history():
    clear()
    print_box("SALES HISTORY", mode="long")

    if not sales_history:
        print_box_error("No sales recorded", mode="long")
        pause()
        return

    print(f"{'RECEIPT':15}{'DATE':25}{'PRODUCT':30}{'QTY':10}{'TOTAL'}")
    Separator(120, "-")

    for s in sorted(sales_history, key=lambda x: x["receipt"]):
        print(
            f"{s['receipt']:15}"
            f"{s['date']:25}"
            f"{s['product']:30}"
            f"{s['quantity']:<10}"
            f"{s['total']}"
        )

 
    total_sales = sum(s["total"] for s in sales_history)

    print("\n")
    Separator(120, "=")
    print(center(f"TOTAL SALES : {total_sales:.2f}", 120))
    

    Separator(120, "=")

    choice = input("\nPrint sales history to file? (y/n): ").lower()

    if choice == "y":
        filename = os.path.join(
            SALES_FOLDER,
            f"sales_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )

        with open(filename, "w", encoding="utf-8") as f:
            f.write(center("SALES HISTORY REPORT", 120) + "\n")
            f.write("=" * 120 + "\n\n")

            f.write(f"{'RECEIPT':15}{'DATE':25}{'PRODUCT':30}{'QTY':10}{'TOTAL'}\n")

            for s in sorted(sales_history, key=lambda x: x["receipt"])  :
                f.write(
                    f"{s['receipt']:15}"
                    f"{s['date']:25}"
                    f"{s['product'][:23]:30}"
                    f"{s['quantity']:<10}"
                    f"{s['total']}\n"
                )

            
            f.write("\n")
            f.write("=" * 120 + "\n")
            f.write(f"TOTAL SALES : {total_sales:.2f}\n")
            f.write("=" * 120 + "\n")

        print(GREEN + f"\nSaved to: {filename}" + RESET)

    pause()


# =========================================================
# EXIT SYSTEM
# =========================================================

def exit_system():
    print("\nAre you sure you want to exit the system? (Y/N)")
    choice = input(">> ").strip().lower()

    if choice == "y":
        clear()
        print("\nExiting system...\nPlease Stand by... \n")
        time.sleep(2)
        clear()
        print_header()
        Separator(60)
        print_box("THANK YOU FOR USING GCV BAKING INVENTORY SYSTEM", mode="short")
        sys.exit()
    elif choice == "n":
        print("\nExit cancelled. Returning to menu...")
        return
    else:
        print("\nInvalid input. Please enter Y or N.")
        exit()

# =========================================================
# MENU
# =========================================================

def menu():
    while True:
        clear()
        print_header()
        print_box("MAIN MENU", mode="short")

        print("[1] Add Product")
        print("[2] View Products")
        print("[3] Update Product")
        print("[4] Delete Product")
        print("[5] Restock")
        print("[6] Sales Transaction")
        print("[7] Search")
        print("[8] Inventory Monitor")
        print("[9] View Sales History")
        print("[0] Exit")

        choice = input("\nChoice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            restock_product()
        elif choice == "6":
            sales()
        elif choice == "7":
            search_product()
        elif choice == "8":
            inventory_monitor()
        elif choice == "9":
            view_sales_history()
        elif choice == "0":
            exit_system()
            clear()
        else:
            print("Invalid")
            pause()

# =========================================================
# RUN SYSTEM
# =========================================================

if login():
    menu()