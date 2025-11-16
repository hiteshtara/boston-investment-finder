import requests

def fetch_redfin(city="Boston"):
    url = "https://www.redfin.com/stingray/api/gis"
    params = {
        "al": 1,
        "market": "boston",
        "num_homes": 200,
        "status": 9,
        "uipt": 1,
    }
    try:
        r = requests.get(url, params=params)
        out = r.json()
        return out.get("payload", {}).get("homes", [])
    except:
        return []
