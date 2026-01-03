# =====================================
# STEP 6: INPUT INTAKE & VALIDATION
# =====================================

base_keywords = [
    "mechanical symbols",
    "engineering drawings",
    "symbols"
]

print("Base Keywords:")
print(base_keywords)


# =====================================
# STEP 7: AI KEYWORD EXPANSION (MOCK)
# =====================================
# NOTE: LLM quota issue ki wajah se
# mock expansion use kar rahe hain

expanded_keywords = [
    "hydraulic symbols",
    "pneumatic symbols",
    "welding symbols engineering drawing",
    "electrical schematic symbols",
    "bearing symbols mechanical drawing",
    "valve symbols P&ID",
    "pump symbols engineering",
    "GD&T symbols",
    "mechanical fastener symbols",
    "ISO mechanical symbols"
]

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
# STEP 9: SAVE IMAGE URLs TO FILE
# =====================================

output_file = "image_urls.txt"

with open(output_file, "w", encoding="utf-8") as f:
    for record in all_image_records:
        # record ek dict hai: {"image_url": ..., "source_url": ...}
        f.write(record["image_url"] + "\n")

print("\nimage_urls.txt file created successfully")
print(f"Total URLs saved: {len(all_image_records)}")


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





