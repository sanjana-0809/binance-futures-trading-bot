import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()


class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise RuntimeError("API credentials not found in .env")

        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, **kwargs):
        return self.client.futures_create_order(**kwargs)
