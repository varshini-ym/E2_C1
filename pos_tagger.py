import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

# Download all required packages
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

# Mapping dictionary for POS tags
TAG_MEANINGS = {
    'NN': 'noun, singular',
    'NNS': 'noun, plural',
    'NNP': 'proper noun, singular',
    'NNPS': 'proper noun, plural',
    'VB': 'verb, base form',
    'VBD': 'verb, past tense',
    'VBG': 'verb, gerund/present participle',
    'VBN': 'verb, past participle',
    'JJ': 'adjective',
    'RB': 'adverb',
    'DT': 'determiner',
    'IN': 'preposition/subordinating conjunction',
    'PRP': 'personal pronoun',
    'CC': 'coordinating conjunction',
    'UH': 'interjection'
}

# Function definition
def tag_and_explain(sentence):

    # Tokenize the sentence
    tokens = word_tokenize(sentence)

    # Apply POS tagging
    tagged_words = pos_tag(tokens)

    results = []

    # Convert tags into plain English meanings
    for word, tag in tagged_words:

        # Graceful fallback for unknown tags
        meaning = TAG_MEANINGS.get(tag, "unknown / other")

        results.append((word, tag, meaning))

    return results


# Demo sentence
sentence = "The smart student writes quickly."

# Call the function
output = tag_and_explain(sentence)

# Print results
for item in output:
    print(item)