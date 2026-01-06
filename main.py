
from utils.validators import clean_keywords



# STEP 1: Input Intake & Validation
raw_keywords = [
    "Mechanical Symbols",
    "engineering drawings ",
    "symbols",
    "animals",
    "flowers"
]

clean_keywords_list = clean_keywords(raw_keywords)

print("Clean Keywords:")
print(clean_keywords_list)

 
#  step 2
from data.expanded_keywords import EXPANDED_KEYWORDS

expanded_keywords = EXPANDED_KEYWORDS


print("\nExpanded Keywords (Mock):")
print(expanded_keywords)





# =====================================
# STEP 8: IMAGE SEARCH
# =====================================

from tools.image_search import search_images

all_image_records = []

for kw in expanded_keywords:
    print(f"\nSearching images for: {kw}")
    images = search_images(kw, max_images=80)
    all_image_records.extend(images)

print(f"\nTotal image records collected: {len(all_image_records)}")




# =====================================
# STEP 4: REMOVE DUPLICATE IMAGE URLS
# =====================================


seen_urls = set()
unique_image_records = []

for record in all_image_records:
    url = record.get("image_url")
    if url and url not in seen_urls:
        seen_urls.add(url)
        unique_image_records.append(record)

print(f"Unique image records: {len(unique_image_records)}")

# =====================================
# STEP 5: SAVE URLS TO FILE (FIXED)
# =====================================

# =====================================
# STEP: SAVE IMAGE URLS (CORRECT)
# =====================================

with open("image_urls.txt", "w", encoding="utf-8") as f:
    for record in unique_image_records:
        f.write(record["image_url"] + "\n")

print("image_urls.txt file created successfully")
print(f"Total URLs saved: {len(unique_image_records)}")


# =====================================
# STEP 10: DOWNLOAD IMAGES + METADATA
# =====================================

from tools.image_downloader import download_images

IMAGE_DIR = "images/mechanical_symbols"
METADATA_FILE = "metadata/image_metadata.csv"

download_images(
    image_records=all_image_records,
    output_dir=IMAGE_DIR,
    metadata_file=METADATA_FILE
)





