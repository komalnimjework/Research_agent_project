from tools.web_search import web_search

def deep_research(query, steps=5):
    findings = []
    current_query = query

    for i in range(steps):
        results = web_search(current_query)
        if not results:
            break

        findings.extend(results)
        current_query = results[0][:100]  # next intelligent query

    return findings
