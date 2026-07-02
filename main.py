# from delta_api import get_products
# from contract_finder import find_contract
# from parser import parse_command
# from order_executor import place_market_order


# def main():

#     command = input("Enter Command: ")

#     try:

#         trade = parse_command(command)

#         print("\nFetching Products...")

#         products = get_products()

#         print(f"Products Loaded: {len(products)}")

#         contract = find_contract(
#             products=products,
#             strike=int(trade.strike),
#             option_type=trade.option_type,
#             underlying=trade.underlying
#         )

#         if contract:

#             print("\nCONTRACT FOUND\n")

#             print("ID:", contract["id"])
#             print("Symbol:", contract["symbol"])
#             print("Description:", contract["description"])
#             print("Strike:", contract["strike_price"])
#             print("Expiry:", contract["settlement_time"])

#             confirm = input(
#                 "\nPlace Order? (y/n): "
#             )

#             if confirm.lower() == "y":

#                 place_market_order(
#                    product_id=contract["id"],
#                    side=trade.side,
#                    lots=trade.lots
#                 )

#         else:

#             print("\nNo matching contract found.")

#     except Exception as e:

#         print(f"\nError: {e}")


# if __name__ == "__main__":
#     main()







































from parser import parse_command
from delta_api import get_products
from contract_finder import find_contract
from order_executor import place_market_order


def preview_trade(command):

    trade = parse_command(command)

    products = get_products()

    contract = find_contract(
        products=products,
        strike=trade.strike,
        option_type=trade.option_type,
        underlying=trade.underlying
    )

    if contract is None:
        raise Exception("Contract not found")

    return trade, contract


def execute_trade(command):

    trade, contract = preview_trade(command)

    return place_market_order(
    product_id=contract["id"],
    side=trade.side,
    lots=trade.lots,
    contract=contract
)


if __name__ == "__main__":

    command = input("Enter Command: ")

    execute_trade(command)