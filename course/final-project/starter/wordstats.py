"""wordstats: count the words in a piece of text. Standard library only."""
import sys
from collections import Counter

VERSION = "0.1.0"


def count_words(text):
    """Return the number of words (split on spaces)."""
    return len(text.split())


def most_common(text, n=3):
    """Return the n most common words, lowercase, as (word, count) pairs."""
    words = [w.strip(".,").lower() for w in text.split()]
    return Counter(w for w in words if w).most_common(n)


def main(argv):
    if len(argv) != 2:
        print("usage: python wordstats.py \"some text\"")
        return 2
    print("words:", count_words(argv[1]))
    for word, count in most_common(argv[1]):
        print(word, count)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
