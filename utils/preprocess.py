def preprocess_text(text: str) -> str:
    """
    Basic normalization for clinical text.
    """
    text = text.replace("\n", " ")
    text = text.strip()
    return text
