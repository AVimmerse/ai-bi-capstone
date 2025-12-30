import re

def _tokenise(text: str) -> set[str]:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return set(t for t in text.split() if len(t) > 2)

def retrieve(store: dict, query: str, k: int = 4) -> list[tuple[str, str]]:
    """
    Returns list of (name, text_chunk).
    We score store items by keyword overlap.
    """
    q_tokens = _tokenise(query)
    candidates = []

    for name, value in store.items():
        if name.endswith("_table"):
            text = value.to_string()
        elif isinstance(value, (dict, list)):
            text = str(value)
        else:
            text = str(value)

        score = len(q_tokens.intersection(_tokenise(name + " " + text)))
        candidates.append((score, name, text))

    candidates.sort(reverse=True, key=lambda x: x[0])
    top = [(name, text) for score, name, text in candidates[:k] if score > 0]

    # Fallback if no overlap
    if not top:
        top = [("schema", str(store.get("schema", "")))]
    return top
