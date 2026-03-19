import argparse
from bot.orders import place_order
from bot.validators import validate_order_input
from bot.logging_config import setup_logging
from bot.client import get_client
import sys

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Trading Bot")

    # Positional arguments for single order
    parser.add_argument("symbol", nargs='?', help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("side", nargs='?', choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("type", nargs='?', choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("quantity", nargs='?', type=float, help="Order quantity")
    parser.add_argument("price", nargs='?', type=float, default=None, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    orders_to_place = []

    # Single order mode
    if args.symbol and args.side and args.type and args.quantity:
        orders_to_place.append({
            "symbol": args.symbol,
            "side": args.side.upper(),
            "type": args.type.upper(),
            "quantity": args.quantity,
            "price": args.price
        })
    else:
        # Batch orders mode
        try:
            import morders
            orders_to_place = morders.orders_to_place
        except ModuleNotFoundError:
            print("❌ No orders provided and 'morders.py' not found.")
            return
        except AttributeError:
            print("❌ 'orders_to_place' not found in morders.py")
            return

    client = get_client()

    for order in orders_to_place:
        symbol = order.get("symbol")
        side = order.get("side")
        order_type = order.get("type")
        quantity = order.get("quantity")
        price = order.get("price")

        print(f"\n📤 Order Request for {symbol}:")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")
        if order_type == "LIMIT":
            print(f"Price    : {price}")

        try:
            validate_order_input(argparse.Namespace(
                symbol=symbol, side=side, type=order_type, quantity=quantity, price=price
            ))
        except ValueError as e:
            print(f"❌ Validation Error for {symbol}: {e}")
            continue

        try:
            snapshot = client.get_order_book(symbol=symbol, limit=5)
            best_bid = float(snapshot['bids'][0][0])
            best_ask = float(snapshot['asks'][0][0])
            print(f"💹 Current Bid/Ask: {best_bid} / {best_ask}")
        except Exception as e:
            print(f"⚠️ Failed to fetch market prices: {e}")

        try:
            response = place_order(symbol, side, order_type, quantity, price)
            print("\n📥 Order Response:")
            print(f"Order ID      : {response.get('orderId')}")
            print(f"Status        : {response.get('status')}")
            print(f"Executed Qty  : {response.get('executedQty')}")
            
            avg_price = "N/A"
            if response.get("fills"):
                prices = [float(fill["price"]) for fill in response["fills"]]
                avg_price = sum(prices) / len(prices)
            print(f"Avg Price     : {round(avg_price, 2) if avg_price != 'N/A' else 'N/A'}")

            print("\n✅ Order placed successfully!")

        except Exception as e:
            error_msg = str(e)
            if "NOTIONAL" in error_msg:
                print(f"\n❌ Order failed for {symbol}: Order value too small (below exchange minimum for {symbol})")
            else:
                print(f"\n❌ Order failed for {symbol}: {error_msg}")

if __name__ == "__main__":
    main()