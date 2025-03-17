import requests
import pandas as pd
import time

# Base API URL
base_url = "https://www.myntra.com/gateway/v2/search/men-footwear?rows=50&o={offset}&plaEnabled=true&xdEnabled=false"

# Updated headers with your latest cookies
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Referer": "https://www.myntra.com/men-footwear",
    "x-meta-app": "channel=web",
    "x-myntra-app": "deviceID=5b6d65bf-e2ee-4c0e-a43f-278f6d7a2521;customerID=;reqChannel=web;appFamily=MyntraRetailWeb;",
    "x-myntraweb": "Yes",
    "x-requested-with": "browser",
    "cookie": "at=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJbXRwWkNJNklqRWlMQ0owZVhBaU9pSktWMVFpZlEuZXlKdWFXUjRJam9pTjJNeE1EVTJOR1V0WldVMU5TMHhNV1ZtTFdKa1pEVXROVFppWldVeE9ERTNOekkySWl3aVkybGtlQ0k2SW0xNWJuUnlZUzB3TW1RM1pHVmpOUzA0WVRBd0xUUmpOelF0T1dObU55MDVaRFl5WkdKbFlUVmxOakVpTENKaGNIQk9ZVzFsSWpvaWJYbHVkSEpoSWl3aWMzUnZjbVZKWkNJNklqSXlPVGNpTENKbGVIQWlPakUzTlRVME56VTJNemtzSW1semN5STZJa2xFUlVFaWZRLkpDaVZvRm5GNnJrMEJEUnBxdTVtcmFXZTRZNFg4N08tSFZYUkNkVDh1akE=;_d_id=5b6d65bf-e2ee-4c0e-a43f-278f6d7a2521;mynt-eupv=1;_gcl_au=1.1.1973551314.1739923641;_scid=6uZz7GV37d16cgaqEYI5IfP7P2mNPAOf;_fbp=fb.1.1739923641603.225753955515414200;tvc_VID=1;_cs_ex=1; _cs_c=1;ak_bmsc=25DFC7FD837F064D6BA719BB4B5A2B52~000000000000000000000000000000~YAAQHe8ZuPJ3ioyVAQAAIrs3pBtWwM7d2NTScFcJrekWmcX1FnV16nmW2o0ldIDRg6gCOktBI+nbF51cR+Lmj0xB1rzWyUAqZtgYQ0a2wYlCPe5mTEgVzkYqJ9aIB/sWmL2nguSmQwyAthFYgI10DqAQiuisq+ZLVgQym2wgD1rLPxauurnL6Nsn3iYytJaeD5ePUcuSf/ZpZ9CPBGbMsjNsYVl61Htbj4uQe6rSmnEVJsin+87YYGrUjRU0Ur9nbT9RmHVd8Cejv+JdSaQxR+xNYAfR9ccKg5OwKkc0wVZSmEM4r5zVfP4b5ooqjCDh3/BSHHmvvvIAWlDhRPdiKfFTrnXbPvSJolSwHUhOY8DibOvs4MoNNe0XZIFl/aFEnfaXzQfJSZko9QzlB06LTRGpPEoWKDWjWMgVssNQNZyI+QG4CFhRFFmEI2OJBBbd+XkvNcMMOrxSmIrD1w==;x-mynt-pca=ovHODE0aXPn8DTgDRdxTqV0DHuEExkladPxEB2kodnQigaOPOTCFTO7j0jjeEAiDczDTlW5VIFfT_dwPN1XymCOxz-k7QZilLFvB0sq-BLYMjFYW1e8%3D;_ScCbts=%5B%5D;_abck=8DB302A08A39DFCA3607E3DD0ED8116E~0~YAAQHe8ZuDZ4ioyVAQAA3Qw4pA1ZxabMCwvyPHipcPo7UaeSRUV+yljvgmEDr+3nn2VR5G1LyNQshd3Bp/3vQ7g5qh0XLEKrKtU3J6/kYxmCc0NKABwWyl/neawm8/cbtc2Zi3sro1EsK/mGX/2UvRB5m3OiMKdGdzQVpk+vzvFZYuC6KI/6w3OTnafWq93s7tBbD6+rJ0HRtvqUAJjPYzCqITMVxJtrCAC8uHmKudnPkcADUb5eYoIhMJmTadcavAfECySBTM3eu4vGrbqxYkYDtVL7gHCZu0LjEtvcIC2c0UT5L6+FeLeaM99ND+z72fknqKpzChPAXdQUUQ99dSDzFzKyyf5Me8kP4ecKbgEWNHpgCr8+TboZjbUKWzxaslrDrEmcBo1LPxQO5FZnNt2MLHOgWqw8NE1XhF2ljV/QyseEVgsHJpO+joKw7VuOBpifVItvnQS72YJY3qcTlTJ2VYidDwiOlNFAsfmdxior9omgcB8sYyO7/cgeXgIieDnjQvf03uDTnT5XYX/lSam3Xui9kqwSRaobdA==~-1~-1~-1;_ma_session=%7B%22id%22%3A%22da90345e-fb0c-4b06-bada-c68e12d2f0b7-5b6d65bf-e2ee-4c0e-a43f-278f6d7a2521%22%2C%22referrer_url%22%3A%22%22%2C%22utm_medium%22%3A%22%22%2C%22utm_source%22%3A%22%22%2C%22utm_channel%22%3A%22direct%22%7D;_mxab_=config.bucket%3Dregular%3Bhpmweb.mycoupons.revamp%3DRevamp_ver1%3Bcoupon.cart.channelAware%3DchannelAware_Enabled; lt_timeout=1;lt_session=1;microsessid=61;_pv=default; dp=d; utm_track_v1=%7B%22utm_source%22%3A%22direct%22%2C%22utm_medium%22%3A%22direct%22%2C%22trackstart%22%3A1742220444%2C%22trackend%22%3A1742220504%7D;bm_sz=A27DE20F7333B1A1F72D83E2A5ACE46C~YAAQbu8ZuHsDoKOVAQAAqkRupBtMSq5H1C1SybxFkJfelXy24moQ20gWXp+uPwNqc9rzFyXYAfPX+sQimBTS+ToRAfsvx533NwXReqjv6NUPvBTHlr0vBiGzcywnmlMr7+OwNccgEfr81uMf6hIuOZxgrqsB2C41/btV8QhRLIiak92c682+L0YjqGny+uFCIHWnHSQ8VQc7JnNoB9ux3k3D0UKL7IdoXLNLDvKLm2rGXN8eE7ZvJRkAM64EPl6vYcyUSnf/3TrS94hZD1obwPfNsaV6t4FdMhftLz6riIH2ul356Ar+HlbT3oHadmvnfJc8ntTsTHVhze645FQX6/upYQyjQwrlL0w8yFQtEAwGvbTGc1km6+VK495SbB6j4LR7CGOLiNRtwuhW2iJUTeuh5dgDW86WDYZbsbWvnDdWDN2tG+/cL+LpQ0Rv8nNEyeIIjtVesHVw5l3sya/qLO0=~3360312~4274246;ak_RT=z=1&dm=myntra.com&si=f328505d-032a-4245-ba97-e21716bfd49e&ss=m8d4i6px&sl=4&tt=4tp&obo=3&rl=1;utrid=aH4bQRAEXRNYAloDGxlAMCM0MDM1Mjk3NTM5JDI%3D.e892c39fb8cc8bf152052119f49477e3;_xsrf=2nk0GoxoX8zu49oGEcCjPDLvZORKKuWm;user_session=RoWpmyoUweUbZwnKG0c9Pw.7ihxWH4gfxlUUNGGNEQBflViPWJh6pznOT178-6LquNDBjkxnMqLZDvNzrrEZ2xxsE1EvI27AF09p-M1OVcuMvX0SXxfu_EzZ4-xXwdlxnWxAQAST5x3m-ABFLvhazaczsEe4k6s2PcHcE74ILoSSw.1742220445866.86400000.YRde3moefnX9arYC6aX-9TkM86J0gX8gytgggO1T84A;_scid_r=9mZz7GV37d16cgaqEYI5IfP7P2mNPAOf3HpGkA;bm_sv=6A93693C7214413EEE607F6CF58782BC~YAAQbu8ZuLoEoKOVAQAAs3JupBvDd0mUO5pKkWsN/mDyaNBw5tnAIvZX4Lx4F4UxGdvcmgjcKaCVV4+VG8yxCYzXcuzcQQauKG/E2+BySGcV8v5d4jM0YWGBG4vxlsHfsLgLj1VGByjgtr1ztdiYf35kgQbevxVgPEpIaf72QBmxdF3njAM0AxUF3eYppeLct+UA0HjG1BuJ0blIA2QFhvivEEGBxb78ID/3j4eYTjcN9SpWtve/4vJYXCZ773ZPHw==~1"}
# Set max limit
max_products = 200
all_products = []
offset = 0
products_fetched = 0

while products_fetched < max_products:
    print(f"📢 Fetching products from offset: {offset}...")

    # API request
    response = requests.get(base_url.format(offset=offset), headers=headers)

    # Check response status
    if response.status_code == 401:
        print("❌ Unauthorized (401) - Your session might have expired. Copy fresh cookies.")
        break
    elif response.status_code != 200:
        print(f"⚠️ Failed to fetch data! Status Code: {response.status_code}")
        break

    try:
        data = response.json()  # Convert response to JSON
    except Exception as e:
        print(f"🚨 JSON Parsing Error: {e}")
        break

    # Extract products
    products = data.get("products", [])

    if not products:
        print("✅ No more products found. Stopping.")
        break  # Stop if no data

    for product in products:
        if products_fetched >= max_products:  # Stop exactly at 200
            break

        try:
            brand = product.get("brand", "N/A")
            name = product.get("productName", "N/A")
            price = product.get("price", {}).get("discounted", "N/A")
            original_price = product.get("price", {}).get("mrp", "N/A")
            rating = product.get("rating", "N/A")
            reviews_count = product.get("ratingCount", "N/A")

            all_products.append([brand, name, price, original_price, rating, reviews_count])
            products_fetched += 1

        except Exception as e:
            print(f"⚠️ Error processing product: {e}")
            continue

    print(f"✅ Scraped {len(products)} products in this batch... Total: {products_fetched}")

    # Stop if the limit is reached
    if products_fetched >= max_products:
        break

    # Move to next batch
    offset += 50
    time.sleep(2)  # Prevent blocking

# Save to Excel
df = pd.DataFrame(all_products, columns=['Brand', 'Product Name', 'Discounted Price', 'Original Price', 'Rating', 'Reviews Count'])
df.to_excel("myntra_api_scraped_data.xlsx", index=False)

print(f"🎉 Scraping completed! {products_fetched} products saved to 'myntra_api_scraped_data.xlsx'.")
