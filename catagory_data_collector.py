from playwright.sync_api import Playwright, sync_playwright
from time import sleep
import pandas as pd
import os

# LightsLighting data collected

'''''
🗃️ Data Points to Collect
From each eCommerce site, scrape:

# Image URL


# Product URL

'''

def run(playwright: Playwright):  
    browser = playwright.chromium.launch(headless=False, timeout=0)  
    page = browser.new_page()
    cat_data = pd.read_csv("alibaba_data.csv")

    for idx, (title, link) in enumerate(zip(cat_data["Title"], cat_data["Link"])):
        # Replace spaces with underscores in title
        print(f"{idx} -> {title.replace(" & ", "")} | {link}") 


        page.goto(link,timeout=0)
        
        # Scroll to bottom
        # //*[@id="2477972070"]/div/div[3]/div[1]
        page.evaluate("""() => { window.scrollTo(0, document.body.scrollHeight); }""")
        sleep(5)

        datas = page.query_selector(selector="div[class='hugo4-pc-grid hugo4-pc-grid-5 hugo4-pc-grid-list']").query_selector_all(selector="div[class='hugo4-pc-grid-item']")
        print(f"Found {len(datas)} items.")

        # CSV file path
        file_path = f"alibaba_{title.replace(" & ","")}_product_datas.csv"

        # If file doesn't exist, create it with header
        if not os.path.exists(file_path):
            pd.DataFrame(columns=["Title","Price", "Link"]).to_csv(file_path, index=False)

        for d in datas:
            title = d.query_selector("span").get_attribute("title")
            link = d.query_selector("a").get_attribute("href")
            price = d.query_selector("div[class='hugo4-product-price-area']").inner_text() if d.query_selector("span") else "N/A"
            image_url = d.query_selector("img[class='picture-image picture-image-5']").get_attribute("src") if d.query_selector("img") else "N/A"
            # Append directly to CSV
            df = pd.DataFrame([[title,price, link]], columns=["Title","Price", "Link"])
            df.to_csv(file_path, mode='a', header=False, index=False)

            print(f"💾 Saved: {title} -> {link} -> {price}")

    # print(f"✅ Data appended to {file_path}")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
