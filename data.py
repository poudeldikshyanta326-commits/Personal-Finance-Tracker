import os
from datetime import datetime

DATA_FILE = "transactions.txt"
TYPES = ["Income", "Expense"]
CATEGORIES = ["Salary", "Allowance", "Food", "Transport",
              "Rent", "Entertainment", "Study", "Other"]

transactions = []             
state = {"editing_id": None}   
screens = {}                  
                               
def add_transaction(trans_type, date_text, category, amount, description):
    """Add a new transaction (a dictionary) to the list. (FR1)"""
    biggest_id = 0
    for item in transactions:
        if item["id"] > biggest_id:
            biggest_id = item["id"]
    transactions.append({"id": biggest_id + 1, "type": trans_type, "date": date_text,
                         "category": category, "amount": amount, "description": description})


def find_transaction(transaction_id):
    """Return the dictionary with this id, or None if it does not exist."""
    for item in transactions:
        if item["id"] == transaction_id:
            return item
    return None


def update_transaction(transaction_id, trans_type, date_text, category, amount, description):
    """Change the values of an existing transaction. (FR5)"""
    item = find_transaction(transaction_id)
    item["type"] = trans_type
    item["date"] = date_text
    item["category"] = category
    item["amount"] = amount
    item["description"] = description


def delete_transaction(transaction_id):
    """Remove a transaction from the list. (FR6)"""
    transactions.remove(find_transaction(transaction_id))


def load_sample_data():
    """Fill the list with fictional sample transactions (stored as tuples)."""
    samples = [
        ("Income",  "2026-10-01", "Allowance", 300.00, "Sample: allowance"),
        ("Income",  "2026-10-15", "Salary",    450.00, "Sample: part-time job"),
        ("Expense", "2026-10-02", "Rent",      200.00, "Sample: room rent"),
        ("Expense", "2026-10-05", "Food",       35.50, "Sample: groceries"),
        ("Income",  "2026-11-01", "Allowance", 300.00, "Sample: allowance"),
        ("Income",  "2026-11-14", "Salary",    400.00, "Sample: part-time job"),
        ("Expense", "2026-11-02", "Rent",      200.00, "Sample: room rent"),
        ("Expense", "2026-11-06", "Food",       42.75, "Sample: groceries"),
        ("Expense", "2026-11-12", "Study",      60.00, "Sample: textbook"),
        ("Expense", "2026-11-18", "Transport",  15.00, "Sample: bus pass"),
        ("Income",  "2026-12-01", "Allowance", 300.00, "Sample: allowance"),
        ("Expense", "2026-12-03", "Food",       38.20, "Sample: groceries"),
    ]
    for trans_type, date_text, category, amount, description in samples:
        add_transaction(trans_type, date_text, category, amount, description)


def save_data():
    """Write every transaction as one line in the text file. Parts are separated by |"""
    file = open(DATA_FILE, "w")
    for item in transactions:
        parts = [str(item["id"]), item["type"], item["date"], item["category"],
                 str(item["amount"]), item["description"].replace("|", "/")]
        file.write("|".join(parts) + "\n")
    file.close()


def load_data():
    """Read the text file into the list. If there is no file yet, use sample data."""
    if os.path.exists(DATA_FILE):
        file = open(DATA_FILE, "r")
        for line in file:
            parts = line.strip().split("|")
            if len(parts) == 6:   
                transactions.append({"id": int(parts[0]), "type": parts[1], "date": parts[2],
                                     "category": parts[3], "amount": float(parts[4]),
                                     "description": parts[5]})
        file.close()
    else:
        load_sample_data()
        save_data()


def check_input(trans_type, date_text, category, amount_text):
    """Check the form values. Return an error message, or "" if all is OK. (FR7)"""
    if trans_type not in TYPES:
        return "Please choose a type (Income or Expense)."
    if date_text == "":
        return "Please enter a date."
    valid_date = len(date_text) == 10
    if valid_date:
        try:
            datetime.strptime(date_text, "%Y-%m-%d")   
        except ValueError:
            valid_date = False
    if not valid_date:
        return "Date must be a real date written as YYYY-MM-DD."
    if category not in CATEGORIES:
        return "Please choose a category."
    try:
        amount = float(amount_text)
    except ValueError:
        return "Amount must be a number."
    if not 0 < amount < 1000000000:
        return "Amount must be greater than zero."
    return ""


def sort_key(item):
    """Used for sorting: newest date first (and highest id first on the same date)."""
    return (item["date"], item["id"])


def get_filtered(month="All", trans_type="All", category="All"):
    """Return the transactions that match the filters, newest first. (FR2, FR3)"""
    result = []
    for item in transactions:
        month_ok = month == "All" or item["date"][:7] == month   
        type_ok = trans_type == "All" or item["type"] == trans_type
        category_ok = category == "All" or item["category"] == category
        if month_ok and type_ok and category_ok:
            result.append(item)
    result.sort(key=sort_key, reverse=True)
    return result


def get_months():
    """Return the months that have data, newest first, like ['2026-12', '2026-11']."""
    months = []
    for item in transactions:
        if item["date"][:7] not in months:
            months.append(item["date"][:7])
    months.sort(reverse=True)
    return months


def get_totals(month):
    """Return (total income, total expenses) for one month. (FR4)"""
    income = 0.0
    expenses = 0.0
    for item in transactions:
        if item["date"][:7] == month:
            if item["type"] == "Income":
                income = income + item["amount"]
            else:
                expenses = expenses + item["amount"]
    return income, expenses


def clear_table(table):
    """Remove all rows from a table (used by the Home and Transactions screens)."""
    for row in table.get_children():
        table.delete(row)
