import os
import requests
from tqdm import tqdm

API_KEY = "oDkymvRXboBU86kAXSLQyFDn1LkVbRLr"   # put your key here if you have one
QUERY   = "mountains"
SAVE_DIR = "wallpapers"
PER_PAGE = 24   # number of results per page(and wallhaven limit)
PAGES    = 2    # how many pages to fetch

os.makedirs(SAVE_DIR, exist_ok=True)

headers = {"X-API-Key": API_KEY} if API_KEY else {}

for page in range(1, PAGES + 1):
    url = f"https://wallhaven.cc/api/v1/search?q={QUERY}&page={page}&purity=100"
    print(f"Fetching page {page} …")
    resp = requests.get(url, headers=headers, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    for wallpaper in data["data"]:
        img_url = wallpaper["path"]   # direct link to the image
        filename = os.path.join(SAVE_DIR, img_url.split("/")[-1])

        if os.path.exists(filename):
            print(f"Already have {filename}")
            continue

        print(f"Downloading {filename}")
        with requests.get(img_url, stream=True) as r:
            r.raise_for_status()
            total = int(r.headers.get("content-length", 0))
            with open(filename, "wb") as f, tqdm(
                total=total, unit="B", unit_scale=True
            ) as bar:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
                    bar.update(len(chunk))
