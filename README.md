# import pandas as pd
# import requests



# base_url = "https://www.maxfashion.in/in/en/"


# headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://www.maxfashion.in/",
    "Origin": "https://www.maxfashion.in"
}
# searchpoint_url = "https://search.unbxd.io/d11649dadd583dbf85dbd5eb928160e7/ss-unbxd-aapac-prod-Max-LandMark48741709218622/category"

#params foe the search api=params = {
    "rows": "48",
    "page": "3",
    "pagetype": "boolean",
    "p": "allCategories_uFilter:maxmen-tops-polos",
    "facet": "true",
    "selectedfacet": "true",
    "facet.multiselect": "true",
    "fields": ",".join([
        "concept",
        "createDate",
        "employeePrice",
        "isConceptDelivery",
        "name",
        "percentageDiscount",
        "productType",
        "productCode",
        "color",
        "sibiling",
        "price",
        "productUrl",
        "childDetail",
        "summary",
        "uniqueId",
        "wasPrice",
        "imageUrl",
        "gallaryImages",
        "badgeVisible",
        "inStock",
        "approvalStatus",
        "stats",
        "sislogo"
    ]),
    "filter": [
        'inStock:"1"',
        'approvalStatus:"1"'
    ],

# saved it in json and csv

    
    "stats": "price"
}
