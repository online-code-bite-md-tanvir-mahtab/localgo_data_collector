from playwright.sync_api import Playwright, sync_playwright
from time import sleep
import pandas as pd
import os

def run(playwright: Playwright):  
    browser = playwright.chromium.launch(headless=False, timeout=0)  
    page = browser.new_page()
    page.goto("http://www.alibaba.com/")
    
    # Scroll to bottom
    page.evaluate("""() => { window.scrollTo(0, document.body.scrollHeight); }""")
    sleep(5)

    datas = page.query_selector(selector=".slider_inner").query_selector_all(selector=".industry-row")

    # CSV file path
    file_path = "alibaba_data.csv"

    # If file doesn't exist, create it with header
    if not os.path.exists(file_path):
        pd.DataFrame(columns=["Title", "Link"]).to_csv(file_path, index=False)

    for d in datas:
        title = d.query_selector("a").get_attribute("title")
        link = d.query_selector("a").get_attribute("href")
        
        # Append directly to CSV
        df = pd.DataFrame([[title, link]], columns=["Title", "Link"])
        df.to_csv(file_path, mode='a', header=False, index=False)

        print(f"💾 Saved: {title} -> {link}")

    print(f"✅ Data appended to {file_path}")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
