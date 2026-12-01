import re


def clean_transcript(text):

    text = re.sub(r"\[.*?\]", "", text)

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"(.)\1{3,}", r"\1", text)

    return text.strip()