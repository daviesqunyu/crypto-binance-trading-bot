from binance.client import Client
import os
from dotenv import load_dotenv

# Load keys from .env
load_dotenv()
api_key = os.getenv("BINANCE_API_KEY")
api_secret = os.getenv("BINANCE_API_SECRET")
test_mode = os.getenv("TEST_MODE", "False") == "True"

# Use correct client
if test_mode:
    client = Client(api_key, api_secret, testnet=True)  # For testnet
else:
    client = Client(api_key, api_secret)  # For mainnet

# Test account connection
try:
    account = client.get_account()
    print("Connection successful!")
    print(account)
except Exception as e:
    print("Error:", e)
