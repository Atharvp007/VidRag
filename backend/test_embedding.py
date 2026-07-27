import pickle


with open(
    "data/embeddings/kqtD5dpn9C8_embeddings.pkl",
    "rb"
) as f:

    data = pickle.load(f)


print(type(data))

print(data)