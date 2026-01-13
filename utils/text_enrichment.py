# utils/text_enrichment.py

import time
import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt", quiet=True)

def enrich_text_live(text):
    """
    Generator function that yields enriched text chunks.
    """
    sentences = sent_tokenize(text)

    enriched_output = ""
    for i, sentence in enumerate(sentences, 1):
        time.sleep(0.3)  # simulate processing delay
        enriched_output += f"🔹 {sentence}\n\n"
        yield enriched_output
