import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# 1. Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# 2. Connect to existing vector database
vector_db = Chroma(
    collection_name="market_research",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# 3. Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)

# 4. Create retriever
retriever = vector_db.as_retriever(
    search_kwargs={"k": 3}
)

# 5. Get startup idea
startup_idea = input("Enter your startup idea: ")

# 6. Retrieve relevant documents
docs = retriever.invoke(startup_idea)

# 7. Combine retrieved documents
context = "\n\n".join(
    doc.page_content for doc in docs
)

# 8. Create RAG prompt
prompt = PromptTemplate.from_template("""
You are an expert startup business analyst.

Startup Idea:
{startup_idea}

Retrieved Business Information:
{context}

Use the retrieved information to perform:

1. Strengths
2. Weaknesses
3. Opportunities
4. Threats
5. Business recommendations

Do not invent market statistics.
Clearly distinguish retrieved information
from assumptions.
Mention when information is insufficient.
""")

# 9. Create LangChain pipeline
chain = prompt | llm | StrOutputParser()

# 10. Generate response
response = chain.invoke({
    "startup_idea": startup_idea,
    "context": context
})

print("\n===== RETRIEVED CONTEXT =====\n")
print(context)

print("\n===== STARTUPLENS AI REPORT =====\n")
print(response)