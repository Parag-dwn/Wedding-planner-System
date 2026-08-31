from logger import configure_logging

# configure logging early so other modules inherit handlers
configure_logging(log_file="logs/mult-agent.log")

from prompts import WEDDING_PLANNER_AGENT_PROMPT, USER_PROMPT_FOR_MAIN_AGENT
from langchain.agents import create_agent
from models import gemini_model
from agents import delegate_to_subagent1,delegate_to_subagent2
import logging
from langchain.messages import HumanMessage


# asking user for requirements

logging.info("Asking user for their requirements for wedding planning...")

user_requirements = input("Please enter your requirements for wedding planning: \n")

# Update the system prompt

update_system_prompt = WEDDING_PLANNER_AGENT_PROMPT.format(requirements=user_requirements)

#creating main agent

logging.info("INITIALIZING MAIN AGENT....")
main_wedding_planner_agent = create_agent(model="google_genai:gemini-3.6-flash", tools=[delegate_to_subagent1, delegate_to_subagent2], name="MainWeddingPlannerAgent", system_prompt=update_system_prompt)


#Invoke the main agent

logging.info("Invoking the main agent with user requirements...")
main_wedding_planner_agent.invoke({"messages":[HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]})

# Printing the reponse of the main agent
print("\n Main Wedding Planner Agent Response: \n")
print(main_wedding_planner_agent.invoke({"messages":[HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]}))