"""
contract_finder.py

Find nearest-expiry Delta option contract.
"""

from decimal import Decimal


OPTION_MAP = {
    "CE": "call_options",
    "PE": "put_options"
}


def find_contract(
    products,
    strike,
    option_type,
    underlying
):
    contract_type = OPTION_MAP.get(
        option_type.upper()
    )

    if contract_type is None:
        raise ValueError(
            f"Invalid option type: {option_type}"
        )

    matches = []

    for product in products:

        try:

            if product.get("state") != "live":
                continue

            if product.get(
                "contract_type"
            ) != contract_type:
                continue

            asset = product.get(
                "underlying_asset",
                {}
            )

            if asset.get(
                "symbol"
            ) != underlying.upper():
                continue

            product_strike = Decimal(
                str(
                    product.get(
                        "strike_price"
                    )
                )
            )

            target_strike = Decimal(
                str(strike)
            )

            if product_strike != target_strike:
                continue

            matches.append(product)

        except Exception:
            continue

    print(
        f"\nMatching Contracts Found: {len(matches)}"
    )

    if not matches:
        return None

    matches.sort(
        key=lambda p:
        p.get(
            "settlement_time",
            ""
        )
    )

    nearest = matches[0]

    print(
        "\nSelected Contract:"
    )

    print(
        nearest["symbol"]
    )

    return nearest