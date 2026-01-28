import requests

def fetch_crypto():
    # The API bridge/URL
    url = "https://api.coinpaprika.com/v1/tickers/btc-bitcoin"
    
    print("Fetching live Bitcoin data...")
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()  # Converts JSON text to a Python Dictionary
        name = data['name']
        price = data['quotes']['USD']['price']
        print(f"Success! {name} is currently trading at ${price:.2f} USD.")
    else:
        print(f"Error: Could not reach API. Status Code: {response.status_code}")

if __name__ == "__main__":
    fetch_crypto()