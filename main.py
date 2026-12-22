import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("API key not found")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    temperature=0.3
)

prompt = PromptTemplate.from_template("""
You are an expert startup business analyst.

Analyse the following startup idea:

{startup_idea}

Provide a detailed SWOT analysis:

1. Strengths
2. Weaknesses
3. Opportunities
4. Threats

Provide at least 3 points for each category.
Clearly identify assumptions.
Do not invent market statistics.
Conclude with practical recommendations.
""")

chain = prompt | llm | StrOutputParser()

startup_idea = input("Enter your startup idea: ")

response = chain.invoke({
    "startup_idea": startup_idea
})

print("\n===== STARTUPLENS AI =====\n")
print(response)