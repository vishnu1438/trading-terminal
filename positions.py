import json
import os

POSITIONS_FILE = "positions.json"


def load_positions():

    if not os.path.exists(POSITIONS_FILE):
        return []

    with open(POSITIONS_FILE, "r") as f:
        return json.load(f)


def save_positions(data):

    with open(POSITIONS_FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_position(contract, side, qty, price):

    positions = load_positions()

    symbol = contract["symbol"]

    # Check if position already exists
    for p in positions:

        if (
            p["symbol"] == symbol
            and p["side"] == side.upper()
        ):

            old_qty = p["qty"]

            # For compatibility with old positions.json
            old_price = p.get("avg_price", price)

            new_qty = old_qty + qty

            p["avg_price"] = round(
                ((old_price * old_qty) + (price * qty)) / new_qty,
                4
            )

            p["qty"] = new_qty

            save_positions(positions)
            return

    # New Position
    parts = symbol.split("-")

    positions.append({

        "symbol": symbol,

        "underlying": parts[1],

        "strike": parts[2],

        "option_type": "CE" if symbol.startswith("C-") else "PE",

        "side": side.upper(),

        "qty": qty,

        "avg_price": round(price, 4),

        "expiry": contract["settlement_time"],

        "product_id": contract["id"]

    })

    save_positions(positions)


def close_position(contract, side, qty):

    positions = load_positions()

    symbol = contract["symbol"]

    opposite = "SELL" if side.upper() == "BUY" else "BUY"

    new_positions = []

    for p in positions:

        if (
            p["symbol"] == symbol
            and p["side"] == opposite
        ):

            if qty >= p["qty"]:
                continue

            p["qty"] -= qty

        new_positions.append(p)

    save_positions(new_positions)


def get_positions():

    return load_positions()