from tools import search_web
from langchain.agents import create_agent
import logging
from langchain.tools import tool
from langchain.messages import HumanMessage
from models import gemini_model

#configure logging



# creating subagents

logging.info("INITIALIZING SUBAGENT1....")
subagent1 = create_agent(model=gemini_model,tools=[search_web], name="SubAgent1")

logging.info("INITIALIZING SUBAGENT2....")
subagent2 = create_agent(model=gemini_model,tools=[search_web], name="SubAgent2")


@tool
def delegate_to_subagent1(query:str) ->str:
    """ Search the web for a given topic by delegating the task to SubAgent1 to do so."""
    logging.info(f"Delegating task to SubAgent1: {query}")
    response = subagent1.invoke({"messages": [HumanMessage(content=query)]})
    return getattr(response, "content", str(response))


@tool
def delegate_to_subagent2(query:str) ->str:
    """ Search the web for a given topic by delegating the task to SubAgent2 to do so."""
    logging.info(f"Delegating task to SubAgent2: {query}")
    response = subagent2.invoke({"messages": [HumanMessage(content=query)]})
    return getattr(response, "content", str(response))