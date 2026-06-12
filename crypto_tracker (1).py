from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://coinmarketcap.com")

time.sleep(10)

print("Website Opened Successfully")

driver.quit()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

print("Opening CoinMarketCap...")

driver.get("https://coinmarketcap.com")

time.sleep(15)

print("Title:", driver.title)

driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

print("Opening CoinMarketCap...")

driver.get("https://coinmarketcap.com")

time.sleep(15)

print("Title:", driver.title)

driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://coinmarketcap.com")

time.sleep(15)

coins = driver.find_elements("xpath", "//tbody/tr/td[3]//p")

print("Top Cryptocurrency Names:")

for i in range(min(10, len(coins))):
    print(f"{i+1}. {coins[i].text}")

driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://coinmarketcap.com")

time.sleep(15)

coins = driver.find_elements("xpath", "//tbody/tr/td[3]//p")
prices = driver.find_elements("xpath", "//tbody/tr/td[4]")

data = []

for i in range(min(10, len(coins), len(prices))):
    data.append([coins[i].text, prices[i].text])

df = pd.DataFrame(data, columns=["Coin Name", "Price"])

df.to_csv("crypto_prices.csv", index=False)

print("CSV file saved successfully!")

driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Setup Chrome Driver
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Increase page load timeout
driver.set_page_load_timeout(180)

# Open CoinMarketCap
url = "https://coinmarketcap.com/"
driver.get(url)

# Wait for page to load
time.sleep(20)

# Scrape Top 10 Coins
rows = driver.find_elements("xpath", "//tbody/tr")

data = []

for row in rows[:10]:
    cols = row.find_elements("tag name", "td")

    try:
        coin_name = cols[2].text
        price = cols[3].text
        change_24h = cols[4].text
        market_cap = cols[7].text

        data.append([
            coin_name,
            price,
            change_24h,
            market_cap
        ])

    except:
        continue

# Create DataFrame
df = pd.DataFrame(
    data,
    columns=[
        "Coin Name",
        "Price",
        "24h Change",
        "Market Cap"
    ]
)

# Save CSV
df.to_csv("crypto_prices.csv", index=False)

print("Data saved successfully to crypto_prices.csv")

# Close Browser
driver.quit()