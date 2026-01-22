from duckduckgo_search import ddg

def web_search(query):
    results = ddg(query, max_results=5)
    summaries = []

    if results:
        for r in results:
            summaries.append(r["body"])

    return summaries
