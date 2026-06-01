# Reviewer 1: List of Lists
corpus1 = [["dog", "NN"], ["runs", "VBZ"]]

# Reviewer 2: List of Tuples
corpus2 = [("dog", "NN"), ("runs", "VBZ")]

# Reviewer 3: Dictionary of Counts
corpus3 = {"dog": 5, "runs": 3}

print("Reviewer 1:")
print("Stores pairs:", True)
print("Immutable:", False)
print("Hashable:", False)

print("\nReviewer 2:")
print("Stores pairs:", True)
print("Immutable:", True)
print("Hashable:", True)

print("\nReviewer 3:")
print("Stores pairs:", False)
print("Immutable:", False)
print("Hashable:", False)

print("\nRecommendation:")
print("Use a list of tuples because tuples are immutable, hashable, and clearly represent (word, tag) pairs.")