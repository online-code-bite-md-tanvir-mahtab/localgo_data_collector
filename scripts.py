from playwright.sync_api import Playwright, sync_playwright
from time import sleep
import pandas as pd
import os


'''''
🗃️ Data Points to Collect
From each eCommerce site, scrape:

# Product Name

# Price (Regular & Discounted)

Image URL

# Shop name

Category

Rating

# Number of Reviews

Product URL

# Availability (In stock / Out of stock)
'''

def run(playwright: Playwright):  
    browser = playwright.chromium.launch(headless=False, timeout=0)  
    page = browser.new_page()
    page.goto("https://www.alibaba.com/product-detail/Customized-Battery-for-Concrete-Pump-Remote_62242212786.html")
    
    # Scroll to bottom
    # //*[@id="2477972070"]/div/div[3]/div[1]
    page.evaluate("""() => { window.scrollTo(0, document.body.scrollHeight); }""")
    sleep(5)

    product_title  = page.query_selector(selector="div[class='product-title-container']").inner_text()
    product_price_range = page.query_selector(selector="div[class='module_price']").query_selector("span").inner_text()
    product_shope_name = page.query_selector(selector="div[class='product-company-info']").query_selector("span[class='company-name detail-separator']").inner_text()
    product_review_count = page.query_selector(selector="span[class='detail-review-item detail-separator']").inner_text()
    product_availability = "In stock" if page.query_selector(selector="span[class='product-availability']") else "Out of stock"
    # in alibaba rating is not available
    # product_rating = page.query_selector(selector="span[class='product-rating']").inner_text()
    print(f"Found data: {product_price_range} for {product_title} by {product_shope_name}   with {product_review_count} reviews. Availability: {product_availability}")

    # datas = page.query_selector(selector="div[class='hugo4-pc-grid hugo4-pc-grid-5 hugo4-pc-grid-list']").query_selector_all(selector="div[class='hugo4-pc-grid-item']")
    # print(f"Found {len(datas)} items.")

    # # CSV file path
    # file_path = "alibaba_Environment_product_datas.csv"

    # # If file doesn't exist, create it with header
    # if not os.path.exists(file_path):
    #     pd.DataFrame(columns=["Title","Price", "Link"]).to_csv(file_path, index=False)

    # for d in datas:
    #     title = d.query_selector("span").get_attribute("title")
    #     link = d.query_selector("a").get_attribute("href")
    #     price = d.query_selector("div[class='hugo4-product-price-area']").inner_text() if d.query_selector("span") else "N/A"
    #     # Append directly to CSV
    #     df = pd.DataFrame([[title,price, link]], columns=["Title","Price", "Link"])
    #     df.to_csv(file_path, mode='a', header=False, index=False)

    #     print(f"💾 Saved: {title} -> {link} -> {price}")

    # print(f"✅ Data appended to {file_path}")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
