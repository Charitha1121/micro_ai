import re

def clean_text(text):
    # Remove extra spaces, newlines, and non-printable characters
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', '', text)  # remove non-ASCII chars
    return text.strip()
