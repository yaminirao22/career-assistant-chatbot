from duckduckgo_search import DDGS

def search_web(query):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=3)

        snippets = []
        for r in results:
            snippets.append(r['body'])

        return " ".join(snippets)

    except Exception as e:
        return f"Web search error: {e}"