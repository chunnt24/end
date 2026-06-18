import requests
import pandas as pd
import time
import os

data = []

for page in range(1, 1001):
    url = "https://gateway.chotot.com/v1/public/ad-listing"

    params = {
        "cg": "2010",
        "limit": 20,
        "o": (page - 1) * 20
    }

    res = requests.get(url, params=params)

    if res.status_code != 200:
        print("Bị block tại page:", page)
        break

    ads = res.json().get("ads", [])

    if not ads:
        print("Hết data")
        break

    for ad in ads:
        data.append({
            "price": ad.get("price"),
            "brand": ad.get("carbrand_name"),
            "model": ad.get("carmodel_name"),
            "year": ad.get("mfdate"),
            "mileage": ad.get("mileage_v2"),
            "area": ad.get("area_name"),
            "fuel": ad.get("fuel"),
            "gearbox": ad.get("gearbox")
        })

    print(f"Page {page} → {len(data)} xe")

    time.sleep(1)

# tạo folder nếu chưa có
os.makedirs("data/raw", exist_ok=True)

df = pd.DataFrame(data)

df.to_csv("data/raw/cars_raw.csv", index=False)

print("DONE:", len(df))