import finnhub
import os
import time
from dotenv import load_dotenv
from finnhub.exceptions import FinnhubAPIException
from database import price_storage, insert_price

# Load environment variables from the .env file
load_dotenv()

def apiCall(symbol):

    price_storage()

    api_key = os.getenv("FINNHUB_API_KEY")
    finnhub_client = finnhub.Client(api_key=api_key)

    while True:
        try:
            raw_data = finnhub_client.quote(symbol)
            price = raw_data['c']
            print(price)
            insert_price(price)
            time.sleep(30)
        except FinnhubAPIException as e:
            if e.status_code == 429:
                print("Rate limit exceded")
                time.sleep(30)

if __name__ == "__main__":
    
    apiCall("NVDA")
