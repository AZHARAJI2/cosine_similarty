import numpy as np
import string

my_documents = [
    "The vast ocean holds many mysteries and is home to countless species.",
    "Data analysis with Python is a powerful skill for anyone in tech.",
    "The history of ancient Rome is fascinating and spans centuries.",
    "A healthy mind and body are key to a long and happy life.",
    "Space travel is a dream for many, pushing the boundaries of human ingenuity."
]

file_labels = [f"text_file_{i + 1}.txt" for i in range(len(my_documents))]

def prepare_text(text):
    return text.lower().translate(str.maketrans('', '', string.punctuation))

clean_docs = [prepare_text(doc) for doc in my_documents]

user_query = prepare_text(input("Enter your search query: "))
query_words = user_query.split()

def create_vector(text_data, keywords):
    vector = np.zeros(len(keywords))

    text_words = text_data.split()
    for i, word in enumerate(keywords):
        vector[i] = text_words.count(word)

    return vector

query_vector = np.ones(len(query_words))
document_vectors = np.array([create_vector(doc, query_words) for doc in clean_docs])

def calc_cosine_similarity(vec1, vec2):
    dot_product = np.dot(vec1, vec2)
    norm_product = np.linalg.norm(vec1) * np.linalg.norm(vec2)
    return dot_product / (norm_product + 1e-10)

all_similarities = np.array([calc_cosine_similarity(query_vector, doc_vec) for doc_vec in document_vectors])

sorted_indices = all_similarities.argsort()[::-1]

print("\nHere are the documents that match your query best:")
found_match = False
for index in sorted_indices:
    if all_similarities[index] > 0:
        print(f"{file_labels[index]} - similarity score: {all_similarities[index]:.3f}")
        found_match = True

if not found_match:
    print("Sorry, no documents matched your search.")