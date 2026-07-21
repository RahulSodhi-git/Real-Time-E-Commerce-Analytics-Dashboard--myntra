import pandas as pd
import time
import random
import re
import shutil
import dash
from dash import dcc, html
import plotly.express as px
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from threading import Thread

# ---------------------- Web Scraping Function ----------------------
def scrape_myntra_data():
    print("\n🔄 Refreshing data...")

    # Chrome options for Selenium
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # On Linux (Codespaces/containers) the browser is "chromium", not "chrome"
    chromium_path = shutil.which("chromium") or shutil.which("chromium-browser")
    if chromium_path:
        chrome_options.binary_location = chromium_path

    # Set up WebDriver
    service = Service()
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Base URL with pagination
    base_url = "https://www.myntra.com/men-tshirts?p={}"
    num_pages = 5
    excel_file = "myntra_live_data.xlsx"

    products = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Timestamp

    # Scraping process
    for page in range(1, num_pages + 1):
        url = base_url.format(page)
        print(f"Scraping Page {page}: {url}")

        try:
            driver.get(url)
            time.sleep(random.uniform(3, 7))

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

    driver.quit()

    # Convert to DataFrame
    df = pd.DataFrame(products, columns=['Timestamp', 'Brand', 'Description', 'Price'])

    # Save or append to Excel
    try:
        existing_df = pd.read_excel(excel_file, engine='openpyxl')
        updated_df = pd.concat([existing_df, df], ignore_index=True)
    except FileNotFoundError:
        updated_df = df

    updated_df.to_excel(excel_file, index=False, engine='openpyxl')
    print(f"✅ Data updated successfully at {timestamp}")

# ---------------------- Dash Web App ----------------------
app = dash.Dash(__name__)

def update_dashboard():
    df = pd.read_excel("myntra_live_data.xlsx", engine='openpyxl')

    # Top 10 Brands by Number of Products
    top_brands = df['Brand'].value_counts().nlargest(10).reset_index()
    top_brands.columns = ['Brand', 'Count']
    fig1 = px.bar(top_brands, x='Brand', y='Count', text='Count', title="Top 10 Brands with Most Products",
                  color='Count', color_continuous_scale='blues')

    # Price Distribution
    fig2 = px.histogram(df, x='Price', nbins=20, title="Price Distribution of T-Shirts",
                        color_discrete_sequence=['blue'])

    # Scatter Plot of Brands vs Prices
    fig3 = px.scatter(df, x='Brand', y='Price', title="Brand-wise Price Distribution",
                      color='Brand', size_max=15, hover_data=['Description'])

    return fig1, fig2, fig3

app.layout = html.Div(children=[
    html.H1("Myntra Live Price Tracker", style={'text-align': 'center'}),
    dcc.Interval(id='interval-component', interval=600000, n_intervals=0),  # Refresh every 10 minutes
    html.Div(children=[
        dcc.Graph(id='brand-chart'),
        dcc.Graph(id='price-chart'),
        dcc.Graph(id='scatter-chart')
    ])
])

@app.callback(
    [dash.Output('brand-chart', 'figure'),
     dash.Output('price-chart', 'figure'),
     dash.Output('scatter-chart', 'figure')],
    [dash.Input('interval-component', 'n_intervals')]
)
def update_charts(n):
    return update_dashboard()

# ---------------------- Run Web Scraper in Background ----------------------
def run_scraper():
    while True:
        scrape_myntra_data()
        time.sleep(600)  # Scrape every 10 minutes

scraper_thread = Thread(target=run_scraper, daemon=True)
scraper_thread.start()

# ---------------------- Run Dash App ----------------------
if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.0.0', port=8050)
