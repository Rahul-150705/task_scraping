import pprint

import pandas as pd
import requests

session = requests.Session()

base_url = "https://www.tatacliq.com/"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "application/json",
    "Referer": base_url
}

home = session.get(base_url, headers=headers, timeout=5)

if home.status_code == 200:
    print("Homepage Loaded Successfully")
else:
    print("Failed To Load Homepage")
    exit()

output = []

page = 1
rows = 50
url = "https://searchbff.tatacliq.com/products/mpl/search"
offset = (page - 1) * rows
params = {
    "searchText": "T SHIRT:relevance:inStockFlag:true",
    "isKeywordRedirect": "false",
    "isKeywordRedirectEnabled": "true",
    "channel": "WEB",
    "isMDE": "true",
    "isTextSearch": "false",
    "isFilter": "false",
    "qc": "false",
    "test": "invizbff.qpsv3-inviz.ab",
    "page": "0",
    # "mcvid": "77624990320514711820165889594427533799",  # optional
    "customerId": "",
    "isSuggested": "false",
    "isFilterDataRequired": "true",
    "isPwa": "true",
    "pageSize": "40",
    "typeID": "all"
}
response = session.get(url, params=params, headers=headers, timeout=5)
if response.status_code != 200:
    print("Page Failed")
data = response.json()

products = data.get("searchresult", [])

for product in products:
    price_info = product.get("price", {})
    selling = price_info.get("sellingPrice", {})
    mrp = price_info.get("mrpPrice", {})

    output.append({
        "product_id": product.get("productId"),
        "title": product.get("productTitle"),
        "brand": product.get("brandname"),
        "color": product.get("productColor"),
        "in_stock": product.get("inStockFlag"),
        "discount_percent": product.get("discountPercent"),

        "selling_price": selling.get("doubleValue"),
        "mrp_price": mrp.get("doubleValue"),

        "currency": selling.get("currencyIso"),

        "rating_count": product.get("ratingCount"),
        "reviews": product.get("totalNoOfReviews"),

        "product_url": base_url.rstrip("/") + product.get("webURL", ""),
        "image_url": "https:" + product.get("imageURL", "")
    })

df = pd.DataFrame(output)

df.to_json("tata_json.json", orient="records", indent=4)
df.to_csv("tata_csv.csv", index=False)

print(f"Saved {len(output)} products.")

