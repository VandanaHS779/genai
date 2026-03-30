import re

def preprocess_text(text):
    if not text or not isinstance(text, str):
        return [], ""

    # Remove URLs and emails
    text = re.sub(r"http\S+|www\S+|@\S+", "", text)

    # Remove numbers
    text = re.sub(r"\d+", "", text)

    # Remove emojis (basic)
    text = re.sub(r"[^\w\s]", " ", text)

    # Convert to lowercase
    text = text.lower()

    # Handle repeated characters (soooo → so)
    text = re.sub(r'(.)\1+', r'\1', text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Tokenization
    tokens = text.split()

    # Remove short words (≤2) except 'no', 'not'
    cleaned_tokens = [
        word for word in tokens 
        if len(word) > 2 or word in ["no", "not"]
    ]

    cleaned_sentence = " ".join(cleaned_tokens)

    return cleaned_tokens, cleaned_sentence



test_sentences = [
    "Get 100% FREE access now!!!",
    "I absolutely looooved this product 😍😍",
    "Worst service ever... 0/10",
    "Call me at 9876543210",
    "This is THE best course!!!",
    "Visit https://openai.com now!",
    "Nooooo this is baaad!!!",
    "OK OK OK I got it",
    "Win $$$ now!!! Limited offer!!!",
    "I am not happy with this"
]

for sentence in test_sentences:
    tokens, clean_sentence = preprocess_text(sentence)
    print("\nOriginal:", sentence)
    print("Tokens:", tokens)
    print("Clean Sentence:", clean_sentence)


def token_analytics(tokens):
    if not tokens:
        return 0, 0, 0

    total = len(tokens)
    unique = len(set(tokens))
    avg_len = sum(len(t) for t in tokens) / total

    return total, unique, round(avg_len, 2)

for sentence in test_sentences:
    tokens, _ = preprocess_text(sentence)
    total, unique, avg = token_analytics(tokens)

    print("\nSentence:", sentence)
    print("Total Tokens:", total)
    print("Unique Tokens:", unique)
    print("Avg Token Length:", avg)


    from collections import Counter

all_tokens = []

for sentence in test_sentences:
    tokens, _ = preprocess_text(sentence)
    all_tokens.extend(tokens)

counter = Counter(all_tokens)

print("Top 10 frequent words:", counter.most_common(10))

print("Top 5 least frequent words:", counter.most_common()[:-6:-1])



def full_pipeline(text_list):
    all_tokens = []
    clean_sentences = []

    for text in text_list:
        tokens, clean_sentence = preprocess_text(text)
        all_tokens.extend(tokens)
        clean_sentences.append(clean_sentence)

    return {
        "tokens": all_tokens,
        "clean_sentences": clean_sentences
    }


# Run pipeline
result = full_pipeline(test_sentences)

print("\nAll Tokens:", result["tokens"])
print("\nClean Sentences:", result["clean_sentences"])



edge_cases = ["", "😍😍😍", "123456789"]

for case in edge_cases:
    tokens, sentence = preprocess_text(case)
    print("\nInput:", case)
    print("Tokens:", tokens)
    print("Clean Sentence:", sentence)


import re

def preprocess_text(text):
    # your code
    return [], ""