# Copyright (c) 2026. Jac LL.
# All Rights Reserved.


import csv

from pathlib import Path
from datetime import datetime

from playwright.sync_api import sync_playwright

# Map browsers and websites to test

PLAYWRIGHT_BROWSERS = ["chromium", "firefox", "webkit"]

TEST_SITES = [
    "https://www.bing.com",
    "https://www.channelnewsasia.com",
    "https://www.dailymail.co.uk",
    "https://www.foxnews.com",
    "https://www.google.com",
    "https://www.msn.com",
    "https://www.tiktok.com",
    "https://www.x.com",
    "https://www.yahoo.com",
    "https://httpbin.org/cookies/set?test=linux_chrome",
]


# Define cookie-extraction functions fromdifferent browsers (except Safari which only works on MacOS)

def extract_brave_cookies():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/brave-browser",
            headless=True,
            args =["--no-sandbox", "--disable-dev-shm-usage"]
        )
        context = browser.new_context()
        page = context.new_page()

        for url in TEST_SITES:
            page.goto(url)

        cookies = context.cookies()
        browser.close()
        return cookies
    

def extract_chrome_cookies():     
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/google-chrome",
            headless=True,
            args =["--no-sandbox", "--disable-dev-shm-usage"]
        )
        context = browser.new_context()
        page = context.new_page()

        for url in TEST_SITES:
            page.goto(url)

        cookies = context.cookies()
        browser.close()
        return cookies
        

def extract_edge_cookies():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path="/usr/bin/microsoft-edge",
            headless=True,
            args =[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--disable-extensions"
            ]
        )
        context = browser.new_context()
        page = context.new_page()

        for url in TEST_SITES:
            page.goto(url)

        cookies = context.cookies()
        browser.close()
        return cookies
                    
def extract_firefox_cookies():
    with sync_playwright() as p:
        browser = p.firefox.launch(
            executable_path= "/usr/bin/firefox",
            headless=True,
            args =["--no-sandbox", "--disable-dev-shm-usage"]
        ) 
        context = browser.new_context()
        page = context.new_page()

        for url in TEST_SITES:
            page.goto(url)

        cookies = context.cookies()
        browser.close()
        return cookies


# Write and save cookies to csv files

def save_cookies_to_csv(cookies, browser_name):
    if not cookies:
        print(f"No cookies to dave for {browser_name}")
        return

    filename = f"cookies_{browser_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    fieldnames = ["name","value","domain","path","expires","httpOnly","secure","sameSite"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        wwriter.headwriter()
        for cookie in cookies:
            writer.writerow({k: cookie.get(k, "") for k in fieldnames})

    print(f"Saved {len(cookies)} cookies to {filename}")


if __name__ == "__main__":
    brave_cookies = extract_brave_cookies()
    save_cookies_to_csv(brave_cookies, "brave")
    
    chrome_cookies = extract_chrome_cookies()
    save_cookies_to_csv(chrome_cookies, "chrome")

    edge_cookies = extract_edge_cookies()
    save_cookeis_to_csv(edge_cookies, "edge")

    firefox_cookies = extract_firefox_cookies()
    save_cookies_to_csv(firefox_cookies, "firefox")

    

    

        
        
        
        
