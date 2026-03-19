

orders_to_place = [
    {
        "symbol": "BTCUSDT",
        "side": "SELL",
        "type": "MARKET",
        "quantity": 0.001
    },
    {
        "symbol": "ETHUSDT",
        "side": "SELL",
        "type": "LIMIT",
        "quantity": 0.01,
        "price": 2200.0
    },
    {
        "symbol": "BNBUSDT",
        "side": "SELL",
        "type": "LIMIT",
        "quantity": 0.05,
        "price": 650.0
    },
    {
        "symbol": "ADAUSDT",
        "side": "SELL",
        "type": "MARKET",
        "quantity": 10
    },
    {
        "symbol": "SOLUSDT",
        "side": "SELL",
        "type": "LIMIT",
        "quantity": 0.2,
        "price": 90.0
    }
]


#To place a single order
#python cli.py BTCUSDT BUY MARKET 0.001
#python cli.py BTCUSDT SELL LIMIT 0.001 2200