# order_executor.py

import os
from dotenv import load_dotenv
from delta_rest_client import DeltaRestClient
from delta_rest_client.delta_rest_client import OrderType

from positions import add_position, close_position

load_dotenv()

client = DeltaRestClient(
    base_url="https://api.india.delta.exchange",
    api_key=os.getenv("DELTA_API_KEY"),
    api_secret=os.getenv("DELTA_API_SECRET")
)


def place_market_order(product_id, side, lots, contract):

    side = side.lower()

    if side not in ["buy", "sell"]:
        raise ValueError("Side must be BUY or SELL")

    print("\n========== ORDER REQUEST ==========")
    print("Product ID :", product_id)
    print("Side       :", side)
    print("Lots       :", lots)
    print("===================================\n")

    try:

        response = client.place_order(
            product_id=product_id,
            size=int(lots),
            side=side,
            order_type=OrderType.MARKET
        )

        print("\n========== ORDER SUCCESS ==========")
        print(response)
        print("===================================\n")

        print("Updating local positions...")

        fill_price = float(response["average_fill_price"])

        if side == "buy":

            print("BUY detected")

            add_position(
                contract=contract,
                side=side,
                qty=int(lots),
                price=fill_price
            )

            print("Position Added Successfully")

        else:

            print("SELL detected")

            close_position(
                contract=contract,
                side=side,
                qty=int(lots)
            )

            print("Position Closed Successfully")

        return response

    except Exception as e:

        print("\n========== ORDER FAILED ==========")
        print("ERROR TYPE :", type(e).__name__)
        print("ERROR      :", e)

        if hasattr(e, "response") and e.response is not None:

            print("\nStatus Code :", e.response.status_code)
            print("Request URL :", e.response.url)
            print("Response    :", e.response.text)

        print("==================================")

        raise