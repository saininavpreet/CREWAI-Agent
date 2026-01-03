import requests
import os
import hashlib
import csv
from datetime import datetime

def download_images(image_records, output_dir, metadata_file):
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(os.path.dirname(metadata_file), exist_ok=True)

    downloaded_hashes = set()

    with open(metadata_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([
            "filename",
            "image_url",
            "context",
            "download_time"
        ])

        count = 0

        for record in image_records:
            img_url = record["image_url"]
            context = record.get("context", "")

            try:
                response = requests.get(img_url, timeout=10)
                if response.status_code != 200:
                    continue

                img_bytes = response.content
                img_hash = hashlib.md5(img_bytes).hexdigest()

                # avoid duplicates
                if img_hash in downloaded_hashes:
                    continue

                downloaded_hashes.add(img_hash)

                filename = f"img_{count}.jpg"
                file_path = os.path.join(output_dir, filename)

                with open(file_path, "wb") as f:
                    f.write(img_bytes)

                writer.writerow([
                    filename,
                    img_url,
                    context,
                    datetime.now().isoformat()
                ])

                count += 1

            except Exception:
                continue

    print(f"\nDownloaded {count} images")
    print(f"Metadata saved to {metadata_file}")
