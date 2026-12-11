

# Copyright (c) 2026. Jac LL.
# All Rights Reserved.


import os
import sqlite3
import shutil
import tempfile
import json
import browser_cookie3


from pathlib import Path
from datetime import datetime


from playwright.sync_api import sync_playwright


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

     

if __name__ == "__main__":
    cookies = extract_chrome_cookies()
    # write/ save cookies into csv file
        
        
        
        
