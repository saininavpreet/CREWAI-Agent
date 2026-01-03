def clean_keywords(keywords):
    cleaned = []

    for word in keywords:
        word = word.strip().lower()
        if word and word not in cleaned:
            cleaned.append(word)

    return cleaned
