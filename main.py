
import tkinter as tk
from tkinter import ttk
from datetime import date

import data
import home_screen
import list_screen

def clear_form():
    """Empty the form and put today's date in the date box."""
    type_box.set("")
    category_box.set("")
    date_entry.delete(0, "end")
    date_entry.insert(0, str(date.today()))
    amount_entry.delete(0, "end")
    description_entry.delete(0, "end")
    error_label.config(text="")


def show_new_form():
    """Show the form empty, ready to add a transaction. (FR1)"""
    data.state["editing_id"] = None
    clear_form()
    form_title.config(text="Add a transaction")
    form_frame.tkraise()


def show_edit_form(transaction_id):
    """Show the form filled with an existing transaction. (FR5)"""
    item = data.find_transaction(transaction_id)
    data.state["editing_id"] = transaction_id
    clear_form()
    type_box.set(item["type"])
    category_box.set(item["category"])
    date_entry.delete(0, "end")
    date_entry.insert(0, item["date"])
    amount_entry.insert(0, str(item["amount"]))
    description_entry.insert(0, item["description"])
    form_title.config(text="Edit transaction")
    form_frame.tkraise()


def save_form():
    """Check the form, then add a new transaction or update the one being edited. (FR7)"""
    trans_type = type_box.get()
    date_text = date_entry.get().strip()
    category = category_box.get()
    amount_text = amount_entry.get().strip()
    description = description_entry.get().strip()

    error = data.check_input(trans_type, date_text, category, amount_text)
    if error != "":
        error_label.config(text=error)         
        return

    amount = float(amount_text)
    if data.state["editing_id"] is None:
        data.add_transaction(trans_type, date_text, category, amount, description)
    else:
        data.update_transaction(data.state["editing_id"], trans_type, date_text,
                                category, amount, description)
    data.save_data()
    data.screens["list_all"]()                



root = tk.Tk()
root.title("Personal Finance Tracker - Team QUATRO")
root.geometry("760x520")

nav_bar = ttk.Frame(root, padding=5)
nav_bar.pack(fill="x")
ttk.Label(nav_bar, text="PERSONAL FINANCE TRACKER", font=("Arial", 11, "bold")).pack(side="left")
ttk.Button(nav_bar, text="Add transaction", command=show_new_form).pack(side="right", padx=2)
ttk.Button(nav_bar, text="Transactions", command=list_screen.show_list).pack(side="right", padx=2)
ttk.Button(nav_bar, text="Home", command=home_screen.show_home).pack(side="right", padx=2)
ttk.Label(root, text="Use fictional sample data - No financial advice").pack(side="bottom", pady=4)


container = ttk.Frame(root, padding=10)
container.pack(fill="both", expand=True)
container.rowconfigure(0, weight=1)
container.columnconfigure(0, weight=1)

home_screen.build(container)       
list_screen.build(container)       


form_frame = ttk.Frame(container)
form_frame.grid(row=0, column=0, sticky="nsew")

form_title = ttk.Label(form_frame, text="Add a transaction", font=("Arial", 16, "bold"))
form_title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
form_labels = ["Type *", "Date * (YYYY-MM-DD)", "Category *", "Amount *", "Description"]
for i in range(len(form_labels)):
    ttk.Label(form_frame, text=form_labels[i]).grid(row=i + 1, column=0, sticky="w", pady=4)
type_box = ttk.Combobox(form_frame, state="readonly", values=data.TYPES, width=22)
date_entry = ttk.Entry(form_frame, width=25)
category_box = ttk.Combobox(form_frame, state="readonly", values=data.CATEGORIES, width=22)
amount_entry = ttk.Entry(form_frame, width=25)
description_entry = ttk.Entry(form_frame, width=50)
type_box.grid(row=1, column=1, sticky="w")
date_entry.grid(row=2, column=1, sticky="w")
category_box.grid(row=3, column=1, sticky="w")
amount_entry.grid(row=4, column=1, sticky="w")
description_entry.grid(row=5, column=1, sticky="w")
ttk.Button(form_frame, text="Save transaction", command=save_form).grid(row=6, column=0, pady=12, sticky="w")
ttk.Button(form_frame, text="Cancel", command=home_screen.show_home).grid(row=6, column=1, pady=12, sticky="w")
error_label = tk.Label(form_frame, text="", fg="red")
error_label.grid(row=7, column=0, columnspan=2, sticky="w")
ttk.Label(form_frame, text="Required fields are marked with *").grid(row=8, column=0, columnspan=2, sticky="w")

data.screens["new_form"] = show_new_form
data.screens["edit"] = show_edit_form

data.load_data()
home_screen.show_home()
root.mainloop()
