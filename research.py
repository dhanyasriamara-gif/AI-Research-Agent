

import os
import json
import wikipedia
from dotenv import load_dotenv
from groq import Groq
from tavily import TavilyClient

# Load API keys
load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not GROQ_API_KEY or not TAVILY_API_KEY:
    raise ValueError("API keys are missing. Check your .env file.")

groq_client = Groq(api_key=GROQ_API_KEY)
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

MODEL = "openai/gpt-oss-20b"
MAX_STEPS = 5


# TOOL 1: Tavily Web Search
def web_search(query):
    try:
        results = tavily_client.search(query=query, max_results=5)

        sources = []
        for item in results.get("results", []):
            sources.append({
                "title": item.get("title", "Web source"),
                "url": item.get("url", ""),
                "content": item.get("content", "")
            })

        return {"tool": "Web Search", "sources": sources}

    except Exception as e:
        return {"tool": "Web Search", "error": str(e)}


# TOOL 2: Wikipedia Search
def wikipedia_search(query):
    try:
        titles = wikipedia.search(query, results=3)
        sources = []

        for title in titles:
            try:
                page = wikipedia.page(title, auto_suggest=False)
                sources.append({
                    "title": page.title,
                    "url": page.url,
                    "content": page.summary[:3000]
                })
            except (
                wikipedia.exceptions.PageError,
                wikipedia.exceptions.DisambiguationError
            ):
                continue

        return {"tool": "Wikipedia Search", "sources": sources}

    except Exception as e:
        return {"tool": "Wikipedia Search", "error": str(e)}


# Tools available to the AI agent
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the internet for current information using Tavily.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "wikipedia_search",
            "description": "Search Wikipedia for general background information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                },
                "required": ["query"]
            }
        }
    }
]


# AI AGENT EXECUTION LOOP
def research_agent(question, max_steps=MAX_STEPS):

    max_steps = max(1, min(int(max_steps), MAX_STEPS))

    messages = [
        {
            "role": "system",
            "content": (
                "You are an intelligent research agent. "
                "Choose between Web Search and Wikipedia Search. "
                "You may use one or both tools when useful. "
                "Examine results before deciding the next action. "
                "When enough information is collected, give a final answer. "
                "Never invent facts or sources."
            )
        },
        {"role": "user", "content": question}
    ]

    all_sources = []
    steps_used = 0

    while steps_used < max_steps:

        response = groq_client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=0.2
        )

        assistant_message = response.choices[0].message

        # Agent has completed its research
        if not assistant_message.tool_calls:
            break

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # Execute the selected tools
        for tool_call in assistant_message.tool_calls[:max_steps - steps_used]:

            try:
                tool_name = tool_call.function.name
                arguments = json.loads(
                    tool_call.function.arguments
                )
                query = arguments.get("query", question)

                if tool_name == "web_search":
                    result = web_search(query)

                elif tool_name == "wikipedia_search":
                    result = wikipedia_search(query)

                else:
                    result = {"error": "Unknown tool."}

            except Exception as e:
                result = {"error": str(e)}

            # Collect sources
            for source in result.get("sources", []):
                if source.get("url") and not any(
                    s["url"] == source["url"] for s in all_sources
                ):
                    all_sources.append(source)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

            steps_used += 1

    # Prepare evidence
    evidence = ""

    for i, source in enumerate(all_sources, start=1):
        evidence += (
            f"\n[{i}] {source['title']}\n"
            f"URL: {source['url']}\n"
            f"Information: {source['content']}\n"
        )

    # Generate final answer
    final_response = groq_client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer using only the supplied evidence. "
                    "Cite factual claims using [1], [2], etc. "
                    "Use only valid source numbers. "
                    "Never invent facts or citations. "
                    "Mention if evidence is insufficient."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Research question: {question}\n\n"
                    f"Evidence:\n{evidence if evidence else 'No sources found.'}"
                )
            }
        ],
        temperature=0.2
    )

    answer = final_response.choices[0].message.content

    return answer, all_sources
