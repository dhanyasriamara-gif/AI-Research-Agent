

import os
from dotenv import load_dotenv
from groq import Groq
from tavily import TavilyClient

# Load API keys
load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY or not TAVILY_API_KEY:
    raise ValueError("API keys are missing. Check your .env file.")

# Connect to Groq and Tavily
groq_client = Groq(api_key=GROQ_API_KEY)
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)


def research_agent(question):

    # Search the internet using Tavily
    search_results = tavily_client.search(
        query=question,
        max_results=5
    )

    sources = search_results.get("results", [])

    if not sources:
        return "No search results found. Try another question.", []

    research_data = ""

    for i, source in enumerate(sources, start=1):
        research_data += f"""
Source {i}:
Title: {source.get('title', '')}
URL: {source.get('url', '')}
Content: {source.get('content', '')}
"""

    # Generate answer using Groq AI
    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful research assistant. "
                    "Answer using only the supplied search results. "
                    "Use simple and clear language. "
                    "Cite factual claims using [1], [2], etc. "
                    "Do not invent facts or sources."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Research question: {question}\n\n"
                    f"Search results:\n{research_data}"
                )
            }
        ],
        temperature=0.3
    )

    answer = response.choices[0].message.content

    return answer, sources
