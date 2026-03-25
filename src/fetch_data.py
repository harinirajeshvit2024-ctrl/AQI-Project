import requests
import pandas as pd

API_TOKEN = "e12d15be9ee473f3b341b977a42ff2ce700d3e19"  # paste your token inside the quotes

CITIES = [
    "delhi", "mumbai", "chennai", "kolkata", "hyderabad",
    "ahmedabad", "pune", "bangalore", "lucknow", "jaipur"
]

def fetch_aqi(city):
    url = f"https://api.waqi.info/feed/{city}/?token={API_TOKEN}"
    response = requests.get(url)
    data = response.json()

    if data["status"] == "ok":
        aqi = data["data"]["aqi"]
        return {"City": city.capitalize(), "AQI": aqi}
    else:
        return {"City": city.capitalize(), "AQI": None}

def fetch_all_cities():
    results = []
    for city in CITIES:
        result = fetch_aqi(city)
        print(f"Fetched {result['City']}: AQI = {result['AQI']}")
        results.append(result)

    df = pd.DataFrame(results)
    df.to_csv("data/aqi_data.csv", index=False)
    print("\nData saved to data/aqi_data.csv!")
    return df

if __name__ == "__main__":
    df = fetch_all_cities()
    print(df)