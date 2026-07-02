# market_data.py

import os
from dotenv import load_dotenv
from delta_rest_client import DeltaRestClient

load_dotenv()

client = DeltaRestClient(
    base_url="https://api.india.delta.exchange",
    api_key=os.getenv("DELTA_API_KEY"),
    api_secret=os.getenv("DELTA_API_SECRET")
)


def get_option_price(symbol):
    """
    Returns the latest market price of an option contract.
    """

    ticker = client.get_ticker(symbol)

    # Try these fields in order
    price = (
        ticker.get("mark_price")
        or ticker.get("last_traded_price")
        or ticker.get("close")
        or ticker.get("spot_price")
    )

    if price is None:
        raise Exception("Unable to fetch option price.")

    return float(price)


if __name__ == "__main__":

    # Example
    symbol = "P-BTC-58000-280626"

    print("Current Price :", get_option_price(symbol))