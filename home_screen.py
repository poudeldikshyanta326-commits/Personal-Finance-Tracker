from tkinter import ttk
import data
w = {}  
def go_to_new_form():
    """Button: open the Add transaction form (the form is in main.py)."""
    data.screens["new_form"]()

def go_to_list():
    """Button: open the Transactions screen (it is in list_screen.py)."""
    data.screens["list"]()

def show_totals(event=None):
    """Show income, expenses and net for the month chosen in the dropdown. (FR4)"""
    income, expenses = data.get_totals(w["month_box"].get())
    w["income_label"].config(text=f"Income total: {income:.2f}")
    w["expense_label"].config(text=f"Expense total: {expenses:.2f}")
    w["net_label"].config(text=f"Net (income minus expenses): {income - expenses:.2f}")

def show_home():
    """Reload the data and bring the Home screen to the front."""
    months = data.get_months()
    w["month_box"]["values"] = months
    if len(months) > 0 and w["month_box"].get() not in months:
        w["month_box"].set(months[0])          
    show_totals()
    data.clear_table(w["table"])
    for item in data.get_filtered()[:8]:       
        w["table"].insert("", "end", values=(item["date"], item["type"],
                                             item["category"], f"{item['amount']:.2f}"))
    w["frame"].tkraise()


def build(container):
    """Create all the widgets of the Home screen inside the container."""
    frame = ttk.Frame(container)
    frame.grid(row=0, column=0, sticky="nsew")
    w["frame"] = frame

    ttk.Label(frame, text="Personal finance summary", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, sticky="w")
    ttk.Label(frame, text="Month:").grid(row=1, column=0, sticky="w", pady=8)
    w["month_box"] = ttk.Combobox(frame, state="readonly", width=12)
    w["month_box"].grid(row=1, column=1, sticky="w")
    w["month_box"].bind("<<ComboboxSelected>>", show_totals)

    w["income_label"] = ttk.Label(frame, text="")
    w["expense_label"] = ttk.Label(frame, text="")
    w["net_label"] = ttk.Label(frame, text="", font=("Arial", 10, "bold"))
    w["income_label"].grid(row=2, column=0, columnspan=3, sticky="w")
    w["expense_label"].grid(row=3, column=0, columnspan=3, sticky="w")
    w["net_label"].grid(row=4, column=0, columnspan=3, sticky="w", pady=(0, 10))

    ttk.Label(frame, text="Recent transactions").grid(row=5, column=0, sticky="w")
    columns = ("Date", "Type", "Category", "Amount")
    w["table"] = ttk.Treeview(frame, columns=columns, show="headings", height=8)
    for name in columns:
        w["table"].heading(name, text=name)
        w["table"].column(name, width=120)
    w["table"].grid(row=6, column=0, columnspan=3, sticky="nsew")

    ttk.Button(frame, text="Add transaction", command=go_to_new_form).grid(row=7, column=0, pady=10, sticky="w")
    ttk.Button(frame, text="View all transactions", command=go_to_list).grid(row=7, column=1, pady=10, sticky="w")

    data.screens["home"] = show_home           
