import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("Tavily API key not found")

# Initialize Tavily
client = TavilyClient(api_key=api_key)

# Get startup idea
startup_idea = input("Enter your startup idea: ")

# Generate search query
query = f"""
{startup_idea} market demand,
competitors, industry trends and business opportunities
"""

# Search the internet
response = client.search(
    query=query,
    search_depth="basic",
    max_results=5
)

# Display search results
print("\n===== LIVE MARKET RESEARCH =====\n")

for i, result in enumerate(response["results"], start=1):

    print(f"\nResult {i}")
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"])
    print("-" * 60)