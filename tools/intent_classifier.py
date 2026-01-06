def classify_and_filter_keywords(keywords):
    image_keywords = []

    # words that usually mean image / diagram content
    visual_indicators = [
        "symbol",
        "diagram",
        "drawing",
        "schematic",
        "icon",
        "p&id",
        "gd&t",
        "layout"
    ]

    for kw in keywords:
        kw_lower = kw.lower()

        # check if keyword is image-friendly
        if any(term in kw_lower for term in visual_indicators):
            image_keywords.append(kw)

    return image_keywords
