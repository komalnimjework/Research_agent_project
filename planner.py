from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate

llm = ChatOpenAI(temperature=0)

def create_research_plan(query):
    prompt = PromptTemplate(
        input_variables=["query"],
        template="""
        You are a financial research planner.
        Create a step-by-step research plan for this query:

        Query: {query}

        Return a numbered research plan.
        """
    )
    return llm.predict(prompt.format(query=query))
