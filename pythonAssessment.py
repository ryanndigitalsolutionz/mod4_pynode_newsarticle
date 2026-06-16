# pythonAssessment.py
import re
from collections import Counter

def count_specific_word(text, word):
    if not text or not word: return 0
    return len(re.findall(r'\b' + re.escape(word.lower()) + r'\b', text.lower()))

def identify_most_common_word(text):
    if not text.strip(): return None
    words = re.findall(r'\b\w+ \b', text.lower())
    return Counter(words).most_common(1)[0][0] if words else None

def calculate_average_word_length(text):
    if not text.strip(): return 0.0
    words = re.findall(r'\b\w+ \b', text)
    return sum(len(w) for w in words) / len(words) if words else 0.0

def count_paragraphs(text):
    if not text.strip(): return 1
    return len([p for p in text.split('\n\n') if p.strip()])

def count_sentences(text):
    if not text.strip(): return 1
    return len(re.findall(r'[.!?]', text))

def main():
    sample_text = "Hello there! Here's my test article. It has two paragraphs.\n\nHere is the second one."
    print("Analyzing text...")
    
    # Simple for loop to check metrics
    funcs = [count_paragraphs, count_sentences, calculate_average_word_length]
    for f in funcs:
        print(f"Metric: {f(sample_text)}")

    active = True
    while active:
        choice = "exit"
        if choice == "exit":
            active = False
        else:
            pass

if __name__ == "__main__":
    main()