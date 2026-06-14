import requests

API_KEY = "e8dec5a14048404f9a8497b4ea4644cf"

def get_market_news():

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q=NIFTY 50 OR NSE OR Sensex OR Indian stock market"
        f"&pageSize=5"
        f"&apiKey={API_KEY}"
    )
    print(url)
    response = requests.get(url)

    data = response.json()

    articles = data.get("articles", [])

    print("\nTop Market News:\n")

    for i, article in enumerate(articles, start=1):
        print(f"{i}. {article['title']}")