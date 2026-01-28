import requests

city = "Mumbai"
url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    if "results" in data:
        location = data['results'][0]
        print(f"City: {location['name']}, {location['country']}")
        print(f"Coordinates: {location['latitude']}, {location['longitude']}")
else:
    print("Could not fetch weather data.")