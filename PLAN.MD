- API to fetch stock price real time
- A algorithm to analyze buy and sell
- Handling transaction and money. Fake money
- A way to track how many stocks I have.


- Python + SQLite + FastAPI, with Streamlit first for the interface.

- On Finnhub's free tier, the rate limit is 60 API calls per minute, paired with a hard burst cap of 30 API calls per second across all plans. There is no fixed daily request cap—you can continuously use up to 60 calls every minute.

stock-trader/
├── app/
│   ├── main.py
│   ├── database.py       # SQLite connection and table creation
│   ├── trading.py        # buy/sell rules, cash checks
│   ├── portfolio.py      # holdings and profit/loss
│   ├── price_api.py      # Finnhub calls
│   └── strategy.py       # buy/sell/hold logic
├── dashboard.py          # Streamlit interface
├── .env
├── .gitignore
├── requirements.txt
└── README.md