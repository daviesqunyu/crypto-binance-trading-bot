import os
from dotenv import load_dotenv

load_dotenv()

print("API KEY:", os.getenv("BINANCE_API_KEY"))
print("API SECRET:", os.getenv("BINANCE_API_SECRET"))
print("TEST_MODE:", os.getenv("TEST_MODE"))
