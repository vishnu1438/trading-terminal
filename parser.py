from dataclasses import dataclass


@dataclass
class TradeCommand:
    underlying: str
    strike: int
    option_type: str
    side: str
    lots: int


VALID_UNDERLYINGS = {
    "BTC",
    "ETH"
}

VALID_OPTION_TYPES = {
    "CE",
    "PE"
}

VALID_SIDES = {
    "BUY",
    "SELL"
}


def validate(parts):

    if len(parts) != 5:
        raise ValueError(
            "Format: BTC 70000 CE BUY 1000"
        )

    underlying, strike, option_type, side, lots = parts

    if underlying not in VALID_UNDERLYINGS:
        raise ValueError(
            f"Invalid underlying: {underlying}"
        )

    if not strike.isdigit():
        raise ValueError(
            "Strike must be numeric"
        )

    if option_type not in VALID_OPTION_TYPES:
        raise ValueError(
            f"Invalid option type: {option_type}"
        )

    if side not in VALID_SIDES:
        raise ValueError(
            f"Invalid side: {side}"
        )

    if not lots.isdigit():
        raise ValueError(
            "Lots must be numeric"
        )


def parse_command(command: str):

    command = command.strip().upper()

    parts = command.split()

    validate(parts)

    return TradeCommand(
        underlying=parts[0],
        strike=int(parts[1]),
        option_type=parts[2],
        side=parts[3],
        lots=int(parts[4])
    )