from pdf_reader import extract_text
from text_cleaner import clean_text
from chunker import chunk_text

path = "sample.pdf"   # make sure this file exists

text = extract_text(path)
cleaned = clean_text(text)
chunks = chunk_text(cleaned)

print("Total chunks:", len(chunks))
print(chunks[0][:300])
