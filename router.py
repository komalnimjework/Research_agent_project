from agents.it_agent import ITAgent
from agents.pharma_agent import PharmaAgent

def route_query(query):
    query_lower = query.lower()

    if "it" in query_lower or "software" in query_lower:
        agent = ITAgent()
    elif "pharma" in query_lower or "drug" in query_lower:
        agent = PharmaAgent()
    else:
        return "❌ This system supports only IT and Pharma financial research."

    return agent.run(query)
