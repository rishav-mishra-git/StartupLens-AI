from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity

# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Sample sentences
sentences = [
    "I want to start a cricket jersey business",
    "I want to sell sports merchandise",
    "I want to develop a hospital management system"
]

# Generate embeddings
vectors = embeddings.embed_documents(sentences)

# Calculate cosine similarity
score1 = cosine_similarity(
    [vectors[0]], [vectors[1]]
)[0][0]

score2 = cosine_similarity(
    [vectors[0]], [vectors[2]]
)[0][0]

print("Sentence 1 vs Sentence 2:", score1)
print("Sentence 1 vs Sentence 3:", score2)