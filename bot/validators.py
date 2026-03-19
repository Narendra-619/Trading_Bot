def validate_order_input(args):
    """
    Validates CLI input arguments for order placement.
    Raises ValueError if validation fails.
    """

    symbol = getattr(args, "symbol", None) or getattr(args, "symbols", None)
    if not symbol:
        raise ValueError("No symbol(s) provided.")

    if isinstance(symbol, list):
        # batch orders
        for s in symbol:
            if not s.isalnum():
                raise ValueError(f"Invalid symbol: {s}")
    else:
        # single order
        if not symbol.isalnum():
            raise ValueError(f"Invalid symbol: {symbol}")

    side = getattr(args, "side", None)
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    order_type = getattr(args, "type", None)
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    quantity = getattr(args, "quantity", None)
    if quantity is None or quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    price = getattr(args, "price", None)
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price must be provided and > 0 for LIMIT orders")

    if order_type == "MARKET" and price is not None:
        print("⚠️ Warning: Price will be ignored for MARKET orders")

    return True