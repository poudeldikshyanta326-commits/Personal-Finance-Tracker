
from tkinter import ttk, messagebox

import data

w = {}   


def set_filters_to_all():
    """Set the three filter boxes back to All."""
    w["month_filter"].set("All")
    w["type_filter"].set("All")
    w["category_filter"].set("All")


def load_list():
    """Fill the table using the chosen filters. (FR2, FR3)"""
    rows = data.get_filtered(w["month_filter"].get(), w["type_filter"].get(),
                             w["category_filter"].get())
    data.clear_table(w["table"])
    income = 0.0
    expenses = 0.0
    for item in rows:       
        w["table"].insert("", "end", iid=str(item["id"]),
                          values=(item["date"], item["type"], item["category"],
                                  f"{item['amount']:.2f}", item["description"]))
        if item["type"] == "Income":
            income = income + item["amount"]
        else:
            expenses = expenses + item["amount"]
    w["count_label"].config(text=f"{len(rows)} result(s) | Income {income:.2f} | "
                                 f"Expenses {expenses:.2f} | Net {income - expenses:.2f}")


def reset_filters():
    """Reset button: show everything again."""
    set_filters_to_all()
    load_list()


def show_list():
    """Reload the data and bring the Transactions screen to the front."""
    w["month_filter"]["values"] = ["All"] + data.get_months()
    if w["month_filter"].get() not in w["month_filter"]["values"]:
        w["month_filter"].set("All")          
    load_list()
    w["frame"].tkraise()


def show_list_all():
    """Show the list with all filters reset (used after saving in the form)."""
    set_filters_to_all()
    show_list()


def get_selected_id():
    """Return the id of the selected row, or None (with a message) if nothing is selected."""
    selection = w["table"].selection()
    if len(selection) == 0:
        messagebox.showinfo("No selection", "Please select a transaction first.")
        return None
    return int(selection[0])


def edit_selected():
    """Button: open the form (in main.py) with the selected transaction. (FR5)"""
    transaction_id = get_selected_id()
    if transaction_id is not None:
        data.screens["edit"](transaction_id)


def delete_selected():
    """Button: delete the selected transaction after the user confirms. (FR6)"""
    transaction_id = get_selected_id()
    if transaction_id is None:
        return
    if messagebox.askyesno("Confirm delete", "Delete this transaction?"):
        data.delete_transaction(transaction_id)
        data.save_data()
        show_list()


def build(container):
    """Create all the widgets of the Transactions screen inside the container."""
    frame = ttk.Frame(container)
    frame.grid(row=0, column=0, sticky="nsew")
    w["frame"] = frame

    ttk.Label(frame, text="Transactions", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=8, sticky="w")
    ttk.Label(frame, text="Month:").grid(row=1, column=0, pady=6)
    w["month_filter"] = ttk.Combobox(frame, state="readonly", width=10)
    w["month_filter"].grid(row=1, column=1)
    ttk.Label(frame, text="Type:").grid(row=1, column=2)
    w["type_filter"] = ttk.Combobox(frame, state="readonly", width=9, values=["All"] + data.TYPES)
    w["type_filter"].grid(row=1, column=3)
    ttk.Label(frame, text="Category:").grid(row=1, column=4)
    w["category_filter"] = ttk.Combobox(frame, state="readonly", width=14, values=["All"] + data.CATEGORIES)
    w["category_filter"].grid(row=1, column=5)
    set_filters_to_all()
    ttk.Button(frame, text="Apply filters", command=load_list).grid(row=1, column=6, padx=4)
    ttk.Button(frame, text="Reset", command=reset_filters).grid(row=1, column=7)

    columns = ("Date", "Type", "Category", "Amount", "Description")
    widths = (90, 70, 110, 80, 260)
    w["table"] = ttk.Treeview(frame, columns=columns, show="headings", height=12)
    for i in range(len(columns)):
        w["table"].heading(columns[i], text=columns[i])
        w["table"].column(columns[i], width=widths[i])
    w["table"].grid(row=2, column=0, columnspan=8, sticky="nsew")
    frame.rowconfigure(2, weight=1)

    w["count_label"] = ttk.Label(frame, text="")
    w["count_label"].grid(row=3, column=0, columnspan=4, sticky="w", pady=6)
    ttk.Button(frame, text="Edit selected", command=edit_selected).grid(row=3, column=5, pady=6)
    ttk.Button(frame, text="Delete selected", command=delete_selected).grid(row=3, column=6, columnspan=2, pady=6)

    data.screens["list"] = show_list           
    data.screens["list_all"] = show_list_all
