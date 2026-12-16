
# BROWSER TRACKER ANALYZER - CONCEPT 

__Privacy focused cross-platform cookie-scrapping and analytics tool across browsers and operating systems.__ 

### Goal
Utilising Data Analytics, Python-based scrapping tools, Streamlit and a Jupyter interactive notebook to highlight the prevalence of cookies and their  behaviour across different browsers and operating systems, to raise awareness about digital privacy and security issues in real-world environments. 

### Key Highlights
- **Cross-platform consistency**: Extracts cookies from Safari(MacOS), Brave(MacOS & Windows), Microsoft Edge(Windows), Chrome(AndroidOS) and Safari(iOS) browser simulation via Playwright. 
- **Privacy & Compliance Focus**:  Captures detailed cookie metadata(domain, name, value, path, secure, httpOnly, expiry, etc), traits highly relevant to data protection, tracking transparency, and regulatory compliance. 
- **Clean Architecture**: Modular scripts, raw data output, and planned interactive dashboard.
- **Real-world skills**: Automation, data-scrapping, cross-OS comparison, EDA, and privacy-conscious development.
- **Dashboard**:  includes inter-OS comparison, e.g quantity & prevalence of cookies in Brave vs Safari vs Explorer at al, running in Windows vs MacOS)
*  **Advanced EDA visualization**: Using Matplotlib and Seaborn
*  **Machine learning pipelines**: Includes clustering + invasiveness detection and prediction across platforms

### Tech Stack 
- **Language**:  Python3
- **Core Libraries**:  Pandas, Pathlib, Playwright, SQLite3, Polars
- **Visualisation**: Streamlit,  Matplotlib, Seaborn, XGBoost
- **Future Enhancements**:  Machine Learning for tracker pattern analysis and risk scoring

### Improvisations (Updated 11 December 2026)
- **Consolidation of scraping tools**:  Plans to combine the scraping tools for different browsers running on the same platform/OS into Master-Scripts.
- **DONE ✅:
  1) **MacOS** Folder containing the Master Py-script for various browsers (Safari/Brave/Chrome/Firefox/Opera), arranged _modularly__ in a single ```extract_cookies_macos.py``` master-file for better directory-integration and performance.
  2) **Windows** Folder containing the Master Py-script for various browsers (Safari/Brave/Chrome/Firefox/Opera), arranged _modularly__ in a single ```extract_cookies_windows_os.py``` master-file for better directory-integration and performance
  3) **Mobile** Folder containing Master Py-script of various _modular__ browser-scraping tools running on **iOS** operating system, utilising **Playwright** simulation.
  4) **Android** Master Py-script equivalent of _modular__ browser-scraping tools running on Android added to  **Mobile** folder.
  5) **Playwright** integration across all desktop scripts - MacOS and Windows - for consistency in results and acceleration of outcome
  6) Inclusion of **Linux** scripts (OS manual Masterscript __and__ Playwright simulation Masterscript)

- **IN PROGRESS ✍🏽:
  1) Additional or complete conversion to asynchronous data production architecture, towards an event-driven architecture (EDA)


### BADGES ###
1. [![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)
2. [![Playwright](https://img.shields.io/badge/Playwright-1.48+-green)](https://playwright.dev/)
3. [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
4. ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
5. ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
6. ![Polars](https://img.shields.io/badge/polars-0075ff?style=for-the-badge&logo=polars&logoColor=white)

---
### FEATURES
- Cross-platform cookie extraction (Brave, Chrome, Safari, MS Edge, iOS, Android) across: MacOS, WindowsOS, AndroidOS, iOS
- Raw data export to CSV
- Breakdown of cookie and domain details, including security
- Streamlit dashboards for amalgamation of results for  comparison
- **Planning**: ML pipelines for tracker clustering and invasiveness prediction

⚠️ __Security & Privacy Disclaimer: Metadata Harvesting__
This repository and its associated tools interacts actively with web-browsers, which may contain sensitive metadata content.
Please be advised that automated scrapping utilities often extract a lot more than just visible information; background metadata like __active session cookies, authentication tokens, IP headers and local storage values can be revealed__.  Running unauthorised scrapping tools, or granting them deep DOM/Inspection privileges poses high security and privacy risks, including account hijacking, private data exposure, and unauthorised tracking.
Any use of third-party utilities, or metadata analysis pipelines within this project comes entirely at user's own risk. 

__The maintainers of this repository disclaim all liability for data breaches or security compromises resulting from external scrapping activities.
Use code with caution.__

__________________________________________________________________________________________________________________________________________________

### PROJECT STRUCTURE & CONFIGURATION ###

```
- 'src/'       - Core analysis logic
- 'notebook/'  - Jupyter notebooks for EDA reports and experiments
- 'scripts/'   - Standalone utilities for data extraction,fingerprinting, reporting, OS subfolders
- 'data/'      - Sample outputs

browse-track-analyze/
├── src/
│   ├── analyzer.py           # Core Python scripts
├── notebook/                 # Jupyter notebook of detailed analysis
│   ├── eda.ipynb
├── scripts/                   # standalone utility scripts
│   ├── fingerprint.py         # Fingerprint detection functions
    └── test.py                # confirms all relevant project libraries & dependencies
    └── compare_cookies.py     # (optional) future merge script
    └── report.py              # Report generation (JSON/CSV/HTML)
    └── Linux/
    ├── extract_cookies_linux_masterscript.py                    # Py Master-script |  Linux 
    └── extract_cookies_linux_playwright_masterscript.py.        # Py PLAYWRIGHT-simulation Master-script | Linux
    └── MacOS/
    │   ├── extract_cookies_macos_masterscript.py                # Py Master-script | MacOS
        └── extract_cookies_macos_playwright_masterscript.py     # Py PLAYWRIGHT-simulation Master-script | MacOS
    └── WindowsOS/    
    │   ├── extract_cookies_windows_os_masterscript.py           # Py Master-script |  Windows
        └── extract_cookies_windows_playwright_masterscript.py   # Py PLAYWRIGHT-simulation Master-script | Windows
    └── Mobile/
    │   ├── extract_cookies_ios_masterscript.py     # Py Master-script for iOS (by Playwright simulation)
        └── extract_cookies_android_masterscript.py # Py Master-script for Android (by Playwright simulation)
├── data/
│   ├── macos_cookies_full.csv    # CSV report from 'scripts/extract_cookies_macos.py' (actual results vary/ more than 1 file may be saved)
│   └── windows_cookies_full.csv  # CSV report from 'scripts/extract_cookies_windows_os.py' (actual results vary/ more than 1 file may be saved)
│   └── brave_ios_emulated_cookies.csv          # CSV report from 'scripts/extract_cookies_brave_ios_emulate.py'        
│   └── safari_ios_emulated_cookies.csv         # CSV report from 'scripts/extract_cookies_safari_ios_emulate.py'
│   └── brave_android_emulated_cookies.csv      # CSV report from 'scripts/extract_cookies_brave_android_os_emulation.py'
│   └── chrome_android_emulated_cookies.csv     # CSV report from 'scripts/extract_cookies_chrome_android_os_emulation.py'
├── app.py                    # Streamlit library - combines all CSV files in 'data/' into dashboard for high-level presentation 
├── requirements.txt
├── README.md
```

### REQUIREMENTS AND DEPENDENCIES ###
See requirements.txt for full list.
**Key dependencies: CSV(SQLite), Pandas, Playwright, Streamlit** <br><br>
NOTE:  Adherence to minimal versions listed for each dependency in 'requirements.txt' is recommended for optimal performance.

### DIRECTIONS: 
1. Install the required libraries and dependencies specified in requirements.txt (above) on your local machine. 
2. Surf the web on the different browsers specified (Brave(MacOS)/Brave(Windows)/MsEdge/Safari/iOS), within a **1-day timeframe** for each and **every** browser, on standard settings. For more accurate results, use the exact same websites (eg Google.com. Yahoo.com, etc) across _all__ browsers, and surf with a regulated timeframe - for instance 15 - 20 minutes, at every website.
3. Download/branch ```browse-track-analyze``` onto your local machine/directory, and run the relevant scripts in Bash to extract cookies from the different browsers. The extracted .csv databases will be stored in the ```FILEPATH/browse-track-analyze/data``` folder of your local directory.


## Installation:
```
bash 
pip install -r  requirements.txt
playwright install  --with-deps
```

### QUICK START ###
```
## Run MacOS Browser(s) cookie extractions
bash
python3  scripts/MacOS/extract_cookies_macos_masterscript.py
         scripts/MacOS/extract_cookies_macos_playwright_masterscript.py 

## Run iOS emulation cookie extraction
python3  scripts/extracts/ios/emulation.py


## Run Windows Browser(s) cookie extractions
Powershell 
python  scripts\WindowsOS\extract_cookies_windows_masterscript.py
        scripts\WindowsOS\extract_cookies_windows_playwright_masterscript.py

## Run AndroidOS emulation cookie extraction
python  scripts\extracts\android\emulation.py

## Create EDA notebook for deeper visual presentation of cookie behaviour analytics (optional)
bash pip3 install jupyter  (if not in system)
Jupyter Notebook
```

### Core Tools (src)
```
## Analysis Tools

Two versions available in `src/`:

- **analyzer.py**  
  Fast CLI tool to process CSVs and generate JSON/CSV/HTML reports.  
  ```bash
  python src/analyzer.py --mode csv --output analysis --format json
  OR
  cd ~/...filepath/PYTHONPATH=. python3 src/analyzer_eda.py --mode csv --output eda_test --format json

- **analyzer_eda.py**
  An extension of 'analyzer.py'. Interactive, scripted EDA version with summaries, stats, and plots.
  Run directly as shown above (bash).
```

## Sample Outputs

**Brave on Windows - Powershell**
![Brave Windows raw Cookies](screenshots/brave_windows_success.png)

**Brave on MacOS - Terminal**
![Brave MacOS raw Cookies](screenshots/Terminal_Success_Brave.png)

**Safari on MacOS - Terminal**
![Safari MacOS raw Cookies](screenshots/Terminal_Success_Safari.png)

**iOS Playwright Simulation - Terminal**
![iOS Simulation Cookies](screenshots/iOS_Simulation_Playwright_Success.png)

**AndroidOS Playwright Simulation  - Terminal**
![Android Simulation Cookies](screenshots/AndroidOS_Simulation_Playwright_Success.png)

### UPDATES - VER.2.0.0 JUL 2026 ###

*  Added Polars to Streamlit dashboard for better consolidation, concise summary, and analysis of amalgamated data from translated datasets (csv)
*  Added XGBoost to Streamlit for a snapshot of machine-learning data analytics to filter and gauge the quantity of three main cookie features- Intrusive, HttpOnly, and Domain Length.
*  Included additional deployment app tools using other platforms apart from Streamlit , eg. Snowflake, Others, etc , for smoother and/or customised application environments.

### UPDATES - VER.2.0.1 AUG 2026 ###
  
*  Inclusion of Android OS, by additional Playwright-simulation scripting .py tools to `/scripts` folder, for Brave and Chrome browsers on Android.
*  Added three additional third-party browsers (Chrome, Firefox, Opera) to MacOS for scrapping
*  Organised separate scrapping tools for all browsers running on MacOS by consolidation into one Master-list - 'extract_cookies_macos.py' file


### FUTURE ROADMAP (LONG-TERM) ###
```
*  Refinement of XGBoost and Scikit-learn for deeper Machine-Learning capabilities further down the pipeline, ideally when CSV data accumulates with substantial volume and bulk
```

### LICENSE ###
```
MIT License
```

### Contact ###

Built by JLL<br>
**All images and screenshots in this repository are copyrighted.**<br>
Please **do not** download, copy, or use them without written permission.

