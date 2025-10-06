# examples/place_trade.py
import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
TEST_MODE = os.getenv("TEST_MODE","False").lower() == "true"
LIVE_CONFIRM = os.getenv("LIVE_CONFIRM","NO")  # must be YES to place real order

if TEST_MODE:
    client = Client(API_KEY, API_SECRET, testnet=True)
else:
    client = Client(API_KEY, API_SECRET)

symbol = "BTCUSDT"

def print_balances():
    acct = client.get_account()
    print("canTrade:", acct.get("canTrade"))
    for b in acct["balances"]:
        if float(b["free"]) > 0:
            print(b["asset"], b["free"])

def place_market_buy_quote(quote_qty_usd: float):
    # Buy using quoteOrderQty (spend quote_qty_usd USDT)
    if TEST_MODE:
        print("TESTNET: creating test order")
        return client.create_test_order(symbol=symbol, side="BUY", type="MARKET", quoteOrderQty=str(quote_qty_usd))
    # live: require explicit confirmation
    if LIVE_CONFIRM != "YES":
        raise SystemExit("LIVE_CONFIRM not YES. Aborting live order.")
    # return client.create_order(symbol=symbol, side="BUY", type="MARKET", quoteOrderQty=str(quote_qty_usd))

def place_market_sell_all(asset_symbol):
    # Sell all free balance for asset_symbol (live only with LIVE_CONFIRM YES)
    acct = client.get_account()
    for b in acct["balances"]:
        if b["asset"] == asset_symbol:
            amt = float(b["free"])
            if amt <= 0:
                raise SystemExit("No free balance to sell.")
            if TEST_MODE:
                print("TESTNET: creating test SELL")
                return client.create_test_order(symbol=asset_symbol+"USDT", side="SELL", type="MARKET", quantity=str(amt))
            if LIVE_CONFIRM != "YES":
                raise SystemExit("LIVE_CONFIRM not YES. Aborting live sell.")
            return client.create_order(symbol=asset_symbol+"USDT", side="SELL", type="MARKET", quantity=str(amt))
    raise SystemExit("Asset not found in balances.")

if __name__ == "__main__":
    print_balances()
    # Example: spend ~1 USDT to buy tiny BTC portion
    try:
        resp = place_market_buy_quote(1)   # change 1 -> desired USD to spend
        print("Order response:", resp)
    except Exception as e:
        print("Error placing order:", e)
