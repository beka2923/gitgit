import requests
import json
import os
import time
import random
from colorama import init, Fore, Style

init(autoreset=True)

# === CONFIGURATION ===
API_BASE = "API_Add"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 13; Termux) Gecko/117.0 Firefox/117.0",
    "Accept": "application/json,text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Referer": "https://anish-axploits.vercel.app/",
    "Connection": "keep-alive"
}

# === Typing Animation ===
def type_effect(text, delay=0.002):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# === Swipe-style Text Animation ===
def swipe_effect(text, delay=0.01):
    for line in text.splitlines():
        for char in line:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

# === Banner ===
def show_banner():
    os.system("clear")
    ascii_banner = f"""{Fore.GREEN}

           _   _ _  _ _    _     __   _  _      __ _ _ _  
     /\   | \ | |_   _|/ __| |  | |   |  \ \ / /   \| |    /  \_   _|   / __| 
    /  \  |  \| | | | | (_ |  |   | |   \ V /| |) | |   | |  |  |    | | | (___   
   / /\ \ | .  | | |  \___ \|  __  |   |  __|   > < |  ___/| |   | |  | || |    | |  \___ \  
  / ____ \| |\  |_| |_ ____) | |  | |   | |____ / . \| |    | |___| |__| || |_   | |  ____) | 
 /_/    \_\_| \_|_____|_____/|_|  |_|   |______/_/ \_\_|    |______\____/_____|  |_| |_____/  

"""
    credit = f"{Fore.RED}{Style.BRIGHT}➤ Credit by ANISH EXPLOITS\n"
    type_effect(ascii_banner, delay=0.0005)
    print(credit)

# === JavaScript-style Formatter ===
def format_as_js(data):
    js_lines = []
    # preserve order if it's an OrderedDict otherwise just iterate
    for key, value in data.items():
        key_str = key
        # pretty JSON-style for values
        value_str = json.dumps(value, ensure_ascii=False)
        js_lines.append(f"  {key_str}: {value_str}")
    return "{\n" + ",\n".join(js_lines) + "\n}"

# === Random Color Swipe Printer ===
def print_colored(text, delay=0.005):
    colors = [Fore.YELLOW, Fore.CYAN, Fore.MAGENTA, Fore.LIGHTBLUE_EX, Fore.LIGHTGREEN_EX]
    for line in text.splitlines():
        color = random.choice(colors)
        for char in line:
            print(color + char, end='', flush=True)
            time.sleep(delay)
        print()

# === Normalize API response into list of dicts ===
def normalize_response(data):
    """
    Accepts the parsed JSON data` and returns a list of record-dicts to display.
    Tries several common shapes so it is robust to small API changes.
    """
    # If the API already returns {'data': [...]}
    if isinstance(data, dict) and "data" in data and data["data"]:
        if isinstance(data["data"], list):
            return data["data"]
        # sometimes data can be a single dict
        if isinstance(data["data"], dict):
            return [data["data"]]

    # If API returns a list at top level
    if isinstance(data, list):
        return data

    # If API returns a single dict with useful fields, wrap it
    if isinstance(data, dict):
        # If dict contains keys that look like user info, return as single record
        likely_keys = {"name", "title", "mobile", "number", "operator", "circle", "state", "sim"}
        if likely_keys.intersection(set(data.keys())):
            return [data]

        # If nested under other keys, try to find the first list/dict child
        for k, v in data.items():
            if isinstance(v, list) and v:
                return v
            if isinstance(v, dict) and v:
                return [v]

    # Fallback: return empty list
    return []

# === Search Function (API) ===
def search_number(number):
    url = f"{API_BASE}{number}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=20)
        raw_text = response.text.strip()

