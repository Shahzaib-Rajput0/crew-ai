from crewai_tools import tool


@tool("Web search tool")
def web_search(query: str) -> str:
    """Search the web for information. Use when you need to find current or factual information."""
    # Placeholder: integrate with SerpAPI, DuckDuckGo, or similar
    return f"Search results for: {query}"


@tool("Calculator tool")
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression. Input should be a valid math expression like '2 + 2'."""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


@tool("Text summarizer")
def summarize_text(text: str, max_length: int = 100) -> str:
    """Summarize text to a shorter length. Provide the text and optional max_length in characters."""
    if len(text) <= max_length:
        return text
    return text[:max_length].rsplit(" ", 1)[0] + "..."
