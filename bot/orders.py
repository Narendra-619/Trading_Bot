import logging
from bot.client import get_client

def place_order(symbol, side, order_type, quantity, price=None):
    """
    Places an order on Binance Testnet.
    """
    client = get_client()
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

        if order_type == "MARKET":
            response = client.create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        elif order_type == "LIMIT":
            response = client.create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=str(price)
            )
        else:
            raise ValueError("Unsupported order type")

        logging.info(f"Order success: {response}")
        return response

    except Exception as e:
        logging.error(f"Order failed: {e}")
        raise


def get_order_book_snapshot(symbol, limit=5):
    """
    Returns the top bids and asks for a symbol.
    """
    client = get_client()
    try:
        order_book = client.get_order_book(symbol=symbol, limit=limit)
        return order_book
    except Exception as e:
        logging.error(f"Failed to get order book for {symbol}: {e}")
        return {"bids": [], "asks": []}