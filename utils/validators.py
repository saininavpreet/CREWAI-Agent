def clean_keywords(keywords):
    cleaned = []

    allowed_terms = [
        "mechanical",
        "engineering",
        "symbol",
        "drawing",
        "schematic",
        "hydraulic",
        "pneumatic",
        "gd&t",
        "valve",
        "pump"
    ]

    for word in keywords:
        word = word.strip().lower()

        if not word:
            continue

        # domain validation
        if any(term in word for term in allowed_terms):
            if word not in cleaned:
                cleaned.append(word)

    return cleaned
