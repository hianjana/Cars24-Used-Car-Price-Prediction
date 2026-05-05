import sys
from playwright.sync_api import sync_playwright
import pandas as pd
import time
import re

# -------- ARGUMENTS --------
if len(sys.argv) != 3:
    print("Usage: python cars24_scraper.py <city> <brand>")
    sys.exit(1)

CITY_NAME = sys.argv[1].lower()
BRAND = sys.argv[2].lower()

BASE_URL = f"https://www.cars24.com/buy-used-{BRAND}-cars-{CITY_NAME}/"
MAX_CARS = 50

# -------- HELPERS --------
def clean_number(text):
    return re.sub(r"[^\d]", "", text) if text else None

def is_valid_car_url(url):
    return re.search(r"/buy-used-.*-\d{6,}/?$", url)

def extract_price(page):
    prices = []
    for el in page.query_selector_all("span:has-text('₹')"):
        num = clean_number(el.inner_text())
        if num and len(num) >= 5:
            prices.append(int(num))
    return str(max(prices)) if prices else None


def scrape_city_brand(city, brand):
    data = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f"\nScraping {brand} cars in {city}...")
        page.goto(BASE_URL, timeout=60000)
        time.sleep(5)

        car_links = set()
        scrolls = 0

        while len(car_links) < MAX_CARS and scrolls < 20:
            page.mouse.wheel(0, 8000)
            time.sleep(2)

            links = page.eval_on_selector_all(
                "a[href*='/buy-used-']",
                "els => els.map(e => e.href)"
            )

            for l in links:
                if is_valid_car_url(l):
                    car_links.add(l)

            print(f"{brand}-{city}: {len(car_links)} links")
            scrolls += 1

        car_links = list(car_links)[:MAX_CARS]

        for idx, link in enumerate(car_links, 1):
            try:
                car_page = browser.new_page()
                car_page.goto(link, timeout=60000)
                time.sleep(2)

                title_el = car_page.query_selector("h1")
                title = title_el.inner_text() if title_el else None

                price = extract_price(car_page)

                specs = car_page.query_selector_all("li")
                specs_text = [s.inner_text() for s in specs]

                year = km = fuel = transmission = owners = None

                for text in specs_text:
                    t = text.lower()
                    if "km driven" in t:
                        km = clean_number(text)
                    elif "fuel" in t:
                        fuel = text.split()[-1]
                    elif "transmission" in t:
                        transmission = text.split()[-1]
                    elif "owner" in t:
                        owners = clean_number(text)
                    elif re.search(r"\b20\d{2}\b", text):
                        year = re.search(r"\b20\d{2}\b", text).group()

                data.append({
                    "city": city.title(),
                    "brand": brand.title(),
                    "title": title,
                    "price": price,
                    "year": year,
                    "kilometers_driven": km,
                    "fuel_type": fuel,
                    "transmission": transmission,
                    "ownership": owners,
                    "url": link
                })

                car_page.close()

            except Exception as e:
                print("Error:", e)

        browser.close()

    df = pd.DataFrame(data)
    df.to_csv("cars24_all_data.csv", mode="a", header=not pd.io.common.file_exists("cars24_all_data.csv"), index=False)


if __name__ == "__main__":
    scrape_city_brand(CITY_NAME, BRAND)
