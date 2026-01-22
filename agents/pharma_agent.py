from planner import create_research_plan
from research_loop import deep_research
from report_generator import generate_report

class PharmaAgent:
    def run(self, query):
        plan = create_research_plan(query)
        research = deep_research(query, steps=7)
        return generate_report(query, plan, research)
