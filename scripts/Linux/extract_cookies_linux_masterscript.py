# Copyright (c) 2026. Jac LL.
# All Rigths Reserved.


import os
import sqlite3
import shutil
import tempfile
import json
import csv
import browser_cookie3
import pandas as pd


from pathlib import Path
from datetime import datetime
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DATA_FOLDER = PROJECT_ROOT/ "data"
DATA_FOLDER.mkdir(exist_ok=True)


# ================================== HELPERS =====================================

def add_metadata(df:pd.DataFrame, browser: str) -> pd.DataFrame:
    """Only adds metadata columns."""
    df = df.copy()
    df["browser"] = browser
    df["os"] = "linux"
    df["timestamp"] = datetime.now().strftime("%Y%m%d  %H:%M:%S")
    return df

def save_clean_cookies(df:pd.DataFrame, output_path: Path) -> None:
    """Keeps only the oroiginal columns and save the clean CSV."""
    columns_to_keep = ["name","value","domain","path","expires","httpOnly","secure"]


    # Ensuring the existence of all required columns for consistency
    missing = [col for col in columns_to_keep if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df_clean = df[columns_to_keep].copy()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(output_path, index=False, encoding="utf-8")

    print(f"✅  Saved {len(df)} cookies in the original clean format -> {output_path} ")
    



# ===================================== BRAVE ====================================

def extract_brave_cookies():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting Brave cookie extraction...")
 
    try:
        cookies = list(browser_cookie3.brave())
        if not cookies:
            print("❌ No Brave cookies found.")
            return None
        
        # Convert to DataFrame (Pandas)
        df = pd.DataFrame([{
            "name": c.name,
            "value": c.value,
            "domain": c.domain,
            "path": c.path,
            "expires":c.expires,
            "httpOnly": c.has_nonstandard_attr("HttpOnly"),
            "secure": c.secure
            } for c in cookies])
            

        # ETL "Transform" process
        df = add_metadata(df, "Brave")
        save_clean_cookies(df, DATA_FOLDER /"brave_linux_cookies.csv")
        print(f" ✅ Successfully extracted {len(df)} Brave cookies")
        return df

    except Exception as e:
        print(f" Brave cookies extraction failed: {e}")
        return None            
    

# ===================================== CHROME ===================================

def extract_chrome_cookies():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting Chrome cookie extraction...")

    try:
        cookies = list(browser_cookie3.chrome())
        if not cookies:
            print("❌ No Chrome cookies found.")
            return None

        # Consolidate into Data Frame (Pandas)
        df = pd.DataFrame([{
            "name": c.name,
            "value": c.value,
            "domain": c.domain,
            "path": c.path,
            "expires": c.expires,
            "httpOnly": c.has_nonstandard_attr("HttpOnly"),
            "secure": c.secure
            } for c in cookies])


        # ETL "Transformation" to CSV file
        df = add_metadata(df, "Chrome")
        save_clean_cookies(df, DATA_FOLDER / "chrome_linux_cookies.csv")
        print(f" ✅ Successfully extracted {len(df)} Chrome cookies.")
        return df

    except Exception as e:
        print(f"Chrome cookies extraction failed: {e}")
        return None


# ===================================== EDGE =====================================

def extract_edge_cookies():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting Edge cookie extraction...")

    try:
        cookies = list(browser_cookie3.edge())
        if not cookies:
            print("❌ No Edge cookies detected. ")
            return None

        # Consolidate  extracted Edge cookies into Pandas (DF)
        df = pd.DataFrame([{
            "name": c.name,
            "value": c.value,
            "domain": c.domain,
            "path": c.path,
            "expires": c.expires,
            "httpOnly": c.has_nonstandard_attr("HttpOnly"),
            "secure": c.secure
            } for c in cookies])


        # ETL "Transformation" to CSV file
        df = add_metadata(df, "Edge")
        save_clean_cookies(df, DATA_FOLDER / "edge_linux_cookies.csv")
        print(f"Successfully extracted {len(df)} Edge cookies.")
        
        return df

    except Exception as e:
        print(f"Edge cookies extraction failed: {e}")
        return None


# ===================================== FIREFOX ===================================

def extract_firefox_cookies():
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting Firefox cookie extraction...")

    try:
        cookies = list(browser_cookie3.firefox())
        if not cookies:
            print(" ❌ No Firefox cookies detected.")
            return None

        # Consolidate and save cookies into CSV
        df = pd.DataFrame([{
            "name": c.name,
            "value": c.value,
            "domain": c.domain,
            "path": c.path,
            "expires": c.expires,
            "httpOnly": c.has_nonstandard_attr("HttpOnly"),
            "secure": c.secure
            } for c in cookies])

        
       #Transformation of cookie metadata to CSV file
        df = add_metadata(df, "Firefox")
        save_clean_cookies(df, DATA_FOLDER / "firefox_linux_cookies.csv")
        print(f" Successfully extracted {len(df)} Firefox cookies.")

        return df

    except Exception as e:
        print(f" Firefox cookie is extraction failed: {e}")
        return None


# ==================================== MAIN ====================================

if __name__ == "__main__":
    print("Extracting Linux cookies....")

    extract_brave_cookies()
    extract_chrome_cookies()
    extract_edge_cookies()
    extract_firefox_cookies()

    print("\n✅ Linux cookie extractions successful.")

    
    
      
        
        
        
        
