def generate_report(query, plan, research_data):
    report = f"""
    FINANCIAL RESEARCH REPORT
    =========================

    QUERY:
    {query}

    RESEARCH PLAN:
    {plan}

    KEY FINDINGS:
    """

    for i, data in enumerate(research_data[:10], 1):
        report += f"\n{i}. {data}\n"

    report += "\n--- END OF REPORT ---"
    return report
