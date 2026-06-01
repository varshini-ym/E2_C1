from collections import defaultdict

def build_lexicon(tagged_tokens):
    lexicon = defaultdict(lambda: defaultdict(int))
    for word, tag in tagged_tokens:
        lexicon[word][tag] += 1
    return lexicon

def most_frequent_tags(lexicon):
    result = {}
    for word, tag_counts in lexicon.items():
        best_tag = max(tag_counts, key=tag_counts.get)
        result[word] = best_tag
    return result

def display_lexicon(lexicon):
    print("\nWORD -> TAG FREQUENCIES")
    print("-" * 35)
    for word, tags in lexicon.items():
        print(f"{word} -> {dict(tags)}")

def display_most_frequent(result):
    print("\nMOST FREQUENT TAGS")
    print("-" * 35)
    for word, tag in result.items():
        print(f"{word} -> {tag}")

def main():
    tagged_tokens = [
        ("book", "NN"),
        ("book", "VB"),
        ("book", "NN"),
        ("run", "VB"),
        ("run", "VB"),
        ("run", "NN"),
        ("apple", "NN"),
        ("apple", "NN"),
        ("eat", "VB"),
        ("eat", "VB"),
        ("eat", "VB"),
    ]
    lexicon = build_lexicon(tagged_tokens)
    display_lexicon(lexicon)
    result = most_frequent_tags(lexicon)
    display_most_frequent(result)

if __name__ == "__main__":
    main()
