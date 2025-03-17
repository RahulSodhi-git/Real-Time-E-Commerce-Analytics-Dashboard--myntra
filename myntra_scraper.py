import pandas as pd
import time
import random
import re
import plotly.express as px
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# Configure Chrome options
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run without opening browser
chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # Avoid detection
chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

# Set up WebDriver
service = Service()  # You can specify path to chromedriver if needed
driver = webdriver.Chrome(service=service, options=chrome_options)

# Base URL with pagination pattern
base_url = "https://www.myntra.com/men-tshirts?p={}"

# Number of pages to scrape
num_pages = 5

# File to store data
excel_file = "myntra_live_data.xlsx"

print("Starting live price tracking... Press Ctrl+C to stop.")

# Infinite loop to refresh data every 10 minutes
while True:
    print("\n🔄 Refreshing data...")

    products = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current timestamp

    # Loop through pages
    for page in range(1, num_pages + 1):
        url = base_url.format(page)
        print(f"Scraping Page {page}: {url}")

        try:
            driver.get(url)
            time.sleep(random.uniform(3, 7))  # Random wait to prevent blocking

            # Extract product details
            items = driver.find_elements(By.CLASS_NAME, "product-productMetaInfo")

            for item in items:
                try:
                    name = item.find_element(By.CLASS_NAME, "product-brand").text
                    description = item.find_element(By.CLASS_NAME, "product-product").text
                    price = item.find_element(By.CLASS_NAME, "product-price").text

                    # Extract numeric price using regex
                    price_numeric = re.search(r'\d+', price)
                    price_numeric = int(price_numeric.group()) if price_numeric else None

                    products.append([timestamp, name, description, price_numeric])
                except:
                    continue

        except Exception as e:
            print(f"Error loading {url}: {e}")

    # Convert to DataFrame
    df = pd.DataFrame(products, columns=['Timestamp', 'Brand', 'Description', 'Price'])

    # Save or append to Excel
    try:
        existing_df = pd.read_excel(excel_file)
        updated_df = pd.concat([existing_df, df], ignore_index=True)  # Append new data
    except FileNotFoundError:
        updated_df = df  # Create new file if it doesn't exist

    updated_df.to_excel(excel_file, index=False)
    print(f"✅ Data updated successfully at {timestamp}")

    # ----------- INTERACTIVE DASHBOARD UPDATE (Plotly) -----------

    # 1️⃣ **Top 10 Brands by Number of Products**
    top_brands = df['Brand'].value_counts().nlargest(10).reset_index()
    top_brands.columns = ['Brand', 'Count']
    fig1 = px.bar(top_brands, x='Brand', y='Count', text='Count', title="Top 10 Brands with Most Products",
                  color='Count', color_continuous_scale='blues')

    # 2️⃣ **Price Distribution**
    fig2 = px.histogram(df, x='Price', nbins=20, title="Price Distribution of T-Shirts", color_discrete_sequence=['blue'])

    # 3️⃣ **Scatter Plot of Brands vs Prices**
    fig3 = px.scatter(df, x='Brand', y='Price', title="Brand-wise Price Distribution",
                      color='Brand', size_max=15, hover_data=['Description'])

    # Show interactive plots
    fig1.show()
    fig2.show()
    fig3.show()

    print("⏳ Waiting for 10 minutes before next refresh...")
    time.sleep(600)  # Wait 10 minutes (600 seconds) before next update
