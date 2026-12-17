import os
import data as logic

logic.DATA_FILE = "test_transactions.txt"   


def reset():
    """Start each test with an empty list and no test file."""
    logic.transactions.clear()
    if os.path.exists(logic.DATA_FILE):
        os.remove(logic.DATA_FILE)


def add_known_data():
    """Four transactions with numbers that are easy to check."""
    logic.add_transaction("Income",  "2026-11-01", "Salary", 500.0, "pay")
    logic.add_transaction("Expense", "2026-11-02", "Food",    40.0, "lunch")
    logic.add_transaction("Expense", "2026-11-03", "Rent",   200.0, "room")
    logic.add_transaction("Income",  "2026-12-01", "Salary", 100.0, "pay")



def test_add_transaction():
    reset()
    logic.add_transaction("Expense", "2026-11-05", "Food", 12.5, "lunch")
    assert len(logic.transactions) == 1
    assert logic.transactions[0]["amount"] == 12.5
    assert logic.transactions[0]["id"] == 1


def test_ids_increase():
    reset()
    add_known_data()
    ids = []
    for item in logic.transactions:
        ids.append(item["id"])
    assert ids == [1, 2, 3, 4]


def test_update_transaction():
    reset()
    add_known_data()
    logic.update_transaction(2, "Expense", "2026-11-09", "Study", 55.0, "book")
    item = logic.find_transaction(2)
    assert item["date"] == "2026-11-09"
    assert item["category"] == "Study"
    assert item["amount"] == 55.0


def test_delete_transaction():
    reset()
    add_known_data()
    logic.delete_transaction(2)
    assert len(logic.transactions) == 3
    assert logic.find_transaction(2) is None



def test_valid_input():
    assert logic.check_input("Expense", "2026-11-05", "Food", "12.50") == ""


def test_missing_type():
    assert logic.check_input("", "2026-11-05", "Food", "5") != ""


def test_missing_date():
    assert logic.check_input("Income", "", "Food", "5") != ""


def test_invalid_date():
    assert logic.check_input("Income", "2026-13-45", "Food", "5") != ""
    assert logic.check_input("Income", "05/11/2026", "Food", "5") != ""


def test_missing_category():
    assert logic.check_input("Income", "2026-11-05", "", "5") != ""


def test_amount_not_a_number():
    assert logic.check_input("Income", "2026-11-05", "Food", "abc") != ""


def test_amount_zero_or_negative():
    assert logic.check_input("Income", "2026-11-05", "Food", "0") != ""
    assert logic.check_input("Income", "2026-11-05", "Food", "-4") != ""



def test_filter_by_month():
    reset()
    add_known_data()
    assert len(logic.get_filtered("2026-11")) == 3


def test_filter_by_type():
    reset()
    add_known_data()
    assert len(logic.get_filtered(trans_type="Income")) == 2


def test_filter_by_category():
    reset()
    add_known_data()
    assert len(logic.get_filtered(category="Food")) == 1


def test_filters_combined():
    reset()
    add_known_data()
    assert len(logic.get_filtered("2026-11", "Expense", "Rent")) == 1


def test_newest_first():
    reset()
    add_known_data()
    result = logic.get_filtered()
    assert result[0]["date"] == "2026-12-01"
    assert result[3]["date"] == "2026-11-01"


def test_months_list():
    reset()
    add_known_data()
    assert logic.get_months() == ["2026-12", "2026-11"]


def test_monthly_totals():
    reset()
    add_known_data()
    income, expenses = logic.get_totals("2026-11")
    assert income == 500.0
    assert expenses == 240.0
    assert income - expenses == 260.0      


def test_totals_for_month_with_no_data():
    reset()
    add_known_data()
    assert logic.get_totals("2025-01") == (0.0, 0.0)




def test_save_and_load():
    reset()
    add_known_data()
    logic.save_data()
    logic.transactions.clear()          
    logic.load_data()                   
    assert len(logic.transactions) == 4
    assert logic.find_transaction(3)["category"] == "Rent"
    reset()                            
