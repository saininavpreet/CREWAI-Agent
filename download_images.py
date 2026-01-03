import os
import requests

# ===== CONFIG =====
URL_FILE = "image_urls.txt"
OUTPUT_DIR = "downloaded_images"
TIMEOUT = 10

# ===== CREATE FOLDER =====
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# ===== READ URLS =====
with open(URL_FILE, "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

print(f"Total URLs found: {len(urls)}")

# ===== DOWNLOAD =====
downloaded = 0
failed = 0

for idx, url in enumerate(urls, start=1):
    try:
        response = requests.get(url, timeout=TIMEOUT)
        if response.status_code == 200:
            ext = url.split(".")[-1].split("?")[0]
            if len(ext) > 5:
                ext = "jpg"

            filename = f"image_{idx}.{ext}"
            filepath = os.path.join(OUTPUT_DIR, filename)

            with open(filepath, "wb") as f:
                f.write(response.content)

            downloaded += 1
            print(f"[✓] Downloaded {filename}")
        else:
            failed += 1
            print(f"[X] Failed {url}")

    except Exception as e:
        failed += 1
        print(f"[ERROR] {url}")

print("\n========== SUMMARY ==========")
print("Downloaded images:", downloaded)
print("Failed images:", failed)
print("Images saved in folder:", OUTPUT_DIR)
