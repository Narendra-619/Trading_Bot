## ## Binance Futures Trading Bot (Testnet)

## 1. Overview
This Python-based trading bot allows automated trading on Binance Futures Testnet. It supports both single orders via CLI and batch orders via a Python file (morders.py).
The bot executes MARKET and LIMIT orders, fetches real-time bid/ask prices, logs activity, and provides detailed execution responses.

## 2. Features

Place single orders or batch orders
Support for MARKET and LIMIT orders
Shows current bid/ask prices before executing trades
Detailed order responses: executed quantity, average price
Clear reporting of order failures (e.g., NOTIONAL errors)
Structured logging for debugging and auditing

## 3. Order Lifecycle
Input Validation: Ensure symbol, side, type, and quantity are valid.
Market Data: Fetch current bid/ask for transparency.
Order Execution: Place order using Binance Testnet API.
Response Handling:
Logs execution status and average price.
Shows reason for failed orders (e.g., NOTIONAL error).
Batch Orders: Loop through multiple orders from morders.py.


## 4. My Approach

Python CLI Design: Supports positional arguments for single orders (BTCUSDT BUY MARKET 0.001) and batch orders (morders.py).
Batch Orders Flexibility: morders.py contains a Python list of dictionaries defining each order.
Transparent Execution: Shows bid/ask before execution, logs average price.
Error Handling: Clearly explains failed transactions (MIN_NOTIONAL is skipped due to API inconsistency).
Structured Logging: Logs timestamped events for debugging and audit trails

## 5. Usage

Single Order (Positional Arguments)
MARKET order 
python cli.py Symbol Type(Market) quantity 
example:
python cli.py BTCUSDT BUY MARKET 0.001

LIMIT ORDER
python cli.py Symbol Type(Limit) quantity price
python cli.py ETHUSDT SELL LIMIT 0.01 2200

BATCH ORDERS(morders.py)
orders_to_place = [
    {"symbol": "BTCUSDT", "side": "BUY", "type": "MARKET", "quantity": 0.001},
    {"symbol": "ETHUSDT", "side": "SELL", "type": "LIMIT", "quantity": 0.01, "price": 2200},
    {"symbol": "BNBUSDT", "side": "BUY", "type": "LIMIT", "quantity": 0.05, "price": 650},
]

Run batch orders:
python cli.py
## 6. Workflow:
 Start
  │
  ▼
User provides order
  │
  ├─► Single Order via CLI (e.g., BTCUSDT BUY MARKET 0.001)
  │
  └─► Batch Orders via morders.py
          │
          ▼
    Validate Order Input
          │
          ▼
    Fetch Current Bid/Ask Prices
          │
          ▼
    Place Order via Binance API
          │
          ▼
    ┌─────────────────────────┐
    │Order Successful?        │
    ├─────────────┬───────────┤
    │Yes          │No         │
    ▼            ▼
Log Success &   Log Failure
Avg Price       with Reason
    │            │
    └────────────┘
          │
          ▼
Next Order / End


## 7. Requirements

-> Python 3.9+
-> pip install -r requirements.txt (include python-binance, argparse)
-> Binance Futures Testnet API key & secret

## 8.  Notes
->MIN_NOTIONAL check is skipped. Orders failing due to notional issues will display clear error messages.
->Always use Testnet before moving to live trading.
->Validate trading symbols and account balance before executing trades.

