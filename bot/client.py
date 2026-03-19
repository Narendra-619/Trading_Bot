import os
import time
import logging
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    """
    Creates and returns a Binance Testnet client
    with proper time synchronization.
    """
    API_KEY = os.getenv("API_KEY")
    API_SECRET = os.getenv("API_SECRET")

    if not API_KEY or not API_SECRET:
        raise ValueError("API keys not found. Set API_KEY and API_SECRET")

    client = Client(API_KEY, API_SECRET)
    client.API_URL = "https://testnet.binance.vision/api"

    # Sync time
    try:
        server_time = client.get_server_time()['serverTime']
        local_time = int(time.time() * 1000)
        client.timestamp_offset = server_time - local_time
        logging.info("Time synchronized with Binance server")
    except Exception as e:
        logging.error(f"Time sync failed: {e}")

    return client