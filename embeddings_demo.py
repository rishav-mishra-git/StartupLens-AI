from langchain_huggingface import HuggingFaceEmbeddings

# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Sample text
text = "I want to start a cricket jersey business"

# Convert text into vector
vector = embeddings.embed_query(text)

# Display results
print("Original Text:", text)
print("Vector Dimensions:", len(vector))
print("First 10 Values:", vector[:10])