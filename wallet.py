import os
from dotenv import load_dotenv
from delta_rest_client import DeltaRestClient

load_dotenv()

client = DeltaRestClient(
    base_url="https://api.india.delta.exchange",
    api_key=os.getenv("DELTA_API_KEY"),
    api_secret=os.getenv("DELTA_API_SECRET")
)


def get_available_balance():

    balances = client.get_all_wallet_balances()

    for wallet in balances:

        if wallet["asset_symbol"] == "USD":

            return {
                "usd": float(wallet["available_balance"]),
                "inr": float(wallet["available_balance_inr"])
            }

    return None


if __name__ == "__main__":

    balance = get_available_balance()

    print(balance)