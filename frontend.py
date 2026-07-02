

import tkinter as tk
from tkinter import scrolledtext
from tkinter import simpledialog
import threading

from main import execute_trade
from wallet import get_available_balance
from positions import get_positions

# ------------------------
# Window
# ------------------------

root = tk.Tk()
positions_window = None

root.title("Delta Quick Trader")

root.geometry("750x500")


title = tk.Label(
    root,
    text="DELTA QUICK TRADER",
    font=("Arial",18,"bold")
)

title.pack(pady=15)


textbox = scrolledtext.ScrolledText(
    root,
    font=("Consolas",16),
    height=5
)

textbox.pack(
    fill="both",
    padx=20
)


status = tk.Label(
    root,
    text="Waiting...",
    fg="blue",
    font=("Arial",12)
)

status.pack(pady=15)


shortcut = tk.Label(
    root,
    text=
    "Ctrl+Enter : Execute Trade\n"
    "Ctrl+B : Wallet Balance\n"
    "Ctrl+H : Open Positions",
    fg="gray",
    font=("Arial",10)
)

shortcut.pack()


# ------------------------
# Execute Trade
# ------------------------

def run_trade():

    command = textbox.get(
        "1.0",
        "end"
    ).strip()

    if command == "":

        status.config(
            text="Enter a command",
            fg="red"
        )

        return

    try:

        execute_trade(command)

        status.config(
            text="ORDER EXECUTED",
            fg="green"
        )

        textbox.delete(
            "1.0",
            "end"
        )

    except Exception as e:

        status.config(
            text=str(e),
            fg="red"
        )


def execute(event=None):

    threading.Thread(
        target=run_trade
    ).start()


# ------------------------
# Wallet Balance
# ------------------------

def show_balance(event=None):

    balance = get_available_balance()

    win = tk.Toplevel(root)

    win.title("Wallet Balance")

    win.geometry("300x180")

    tk.Label(
        win,
        text="AVAILABLE BALANCE",
        font=("Arial",16,"bold")
    ).pack(pady=20)

    tk.Label(
        win,
        text=f"USD : {balance['usd']:.4f}",
        font=("Arial",12)
    ).pack()

    tk.Label(
        win,
        text=f"INR : ₹{balance['inr']:.2f}",
        font=("Arial",12)
    ).pack(pady=5)


    # ------------------------
# Open Positions
# ------------------------

def add_trade(position):

    qty = simpledialog.askinteger(

        "Add Quantity",

        "Enter quantity to ADD:",

        minvalue=1

    )

    if qty is None:
        return

    command = (
        f"{position['underlying']} "
        f"{position['strike']} "
        f"{position['option_type']} "
        f"{position['side']} "
        f"{qty}"
    )

    try:

        execute_trade(command)

        status.config(
            text="Position Increased",
            fg="green"
        )

        if positions_window is not None:
             show_positions()

    except Exception as e:

        status.config(
            text=str(e),
            fg="red"
        )


def close_trade(position):

    qty = simpledialog.askinteger(

        "Close Position",

        f"Current Quantity : {position['qty']}\n\nEnter quantity to CLOSE:",

        minvalue=1,
        maxvalue=position["qty"]

    )

    if qty is None:
        return

    opposite = "SELL"

    if position["side"] == "SELL":
        opposite = "BUY"

    command = (
        f"{position['underlying']} "
        f"{position['strike']} "
        f"{position['option_type']} "
        f"{opposite} "
        f"{qty}"
    )

    try:

        execute_trade(command)

        status.config(
            text="Position Closed Successfully",
            fg="green"
        )

        show_positions()

    except Exception as e:

        status.config(
            text=str(e),
            fg="red"
        )

def show_positions(event=None):

    global positions_window

    # If already open, refresh it
    if positions_window is not None:

        try:
            positions_window.destroy()
        except:
            pass

    positions_window = tk.Toplevel(root)

    positions_window.title("Open Positions")

    positions_window.geometry("650x500")

    positions = get_positions()

    if len(positions) == 0:

        tk.Label(
            positions_window,
            text="No Open Positions",
            font=("Arial",16,"bold")
        ).pack(pady=30)

        return

    tk.Label(
        positions_window,
        text="OPEN POSITIONS",
        font=("Arial",16,"bold")
    ).pack(pady=10)

    for p in positions:

        frame = tk.Frame(
            positions_window,
            relief="solid",
            bd=1,
            padx=10,
            pady=10
        )

        frame.pack(
            fill="x",
            padx=10,
            pady=5
        )

        tk.Label(
            frame,
            text=f"{p['underlying']} {p['strike']} {p['option_type']}",
            font=("Arial",13,"bold")
        ).pack(anchor="w")

        tk.Label(
            frame,
            text=f"Side : {p['side']}"
        ).pack(anchor="w")

        tk.Label(
            frame,
            text=f"Quantity : {p['qty']}"
        ).pack(anchor="w")

        tk.Label(
            frame,
            text=f"Expiry : {p['expiry'][:10]}"
        ).pack(anchor="w")

        btn_frame = tk.Frame(frame)

        btn_frame.pack(anchor="w", pady=8)

        tk.Button(
            btn_frame,
            text="ADD",
            width=10,
            bg="lightgreen",
            command=lambda pos=p: add_trade(pos)
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="CLOSE",
            width=10,
            bg="tomato",
            command=lambda pos=p: close_trade(pos)
        ).pack(side="left", padx=5)

# ------------------------
# Keyboard Shortcuts
# ------------------------

root.bind("<Control-Return>", execute)
root.bind("<Control-b>", show_balance)
root.bind("<Control-h>", show_positions)


# ------------------------
# Focus textbox on startup
# ------------------------

textbox.focus_set()


# ------------------------
# Start Application
# ------------------------

root.mainloop()      