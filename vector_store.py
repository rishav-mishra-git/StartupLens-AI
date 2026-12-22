from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Sample business documents
documents = [
    "Sports merchandise businesses sell jerseys, shoes and accessories.",
    "Cricket memorabilia includes signed jerseys, bats and collectible items.",
    "Fitness startups generate revenue through subscriptions and coaching.",
    "Healthcare startups develop hospital management software.",
    "E-commerce businesses sell products through online platforms.",
    "Sports merchandise companies may require licensing agreements."
]

# Create vector database
vector_db = Chroma(
    collection_name="market_research",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Store documents with unique IDs
vector_db.add_texts(
    texts=documents,
    ids=[f"doc_{i}" for i in range(len(documents))]
)

print("Documents stored successfully!")

# Get user query
query = input("Enter your startup idea: ")

# Retrieve relevant documents
results = vector_db.similarity_search(
    query,
    k=3
)

print("\nRelevant Market Information:\n")

for i, doc in enumerate(results, start=1):
    print(f"{i}. {doc.page_content}")