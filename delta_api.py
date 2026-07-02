import requests

BASE_URL = "https://api.india.delta.exchange/v2"

DEFAULT_TIMEOUT = 10


def get_products(
    contract_types=None,
    underlying_asset_symbols=None,
    states="live"
):

    url = f"{BASE_URL}/products"

    params = {}

    if contract_types:
        params["contract_types"] = contract_types

    if underlying_asset_symbols:
        params["underlying_asset_symbols"] = underlying_asset_symbols

    if states:
        params["states"] = states

    response = requests.get(
        url,
        params=params,
        timeout=DEFAULT_TIMEOUT
    )

    response.raise_for_status()

    data = response.json()

    return data["result"]