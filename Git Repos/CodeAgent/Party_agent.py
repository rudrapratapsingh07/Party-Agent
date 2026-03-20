from huggingface_hub import login 
from smolagents import CodeAgent, tool, InferenceClientModel
from smolagents import CodeAgent, InferenceClientModel
import numpy as np
import time
import datetime
# login()
# # create an account on Hugging face and get the access token (read access should be sufficient)
# # we are going to use the default model "Qwen/Qwen2.5-Coder-32B-Instruct"
# from smolagents import CodeAgent, DuckDuckGoSearchTool, InferenceClientModel
# agent = CodeAgent(tools=[DuckDuckGoSearchTool()], model=InferenceClientModel())
# agent.run("Search for the best music recommendations for a party at the Wayne's mansion."
# Tool to suggest a menu based on the occasion
# @tool
# def suggest_menu(occasion: str) -> str:
#     """
#     Suggests a menu based on the occasion.
#     Args:
#         occasion (str): The type of occasion for the party. Allowed values are:
#                         - "casual": Menu for casual party.
#                         - "formal": Menu for formal party.
#                         - "superhero": Menu for superhero party.
#                         - "custom": Custom menu.
#     """
#     if occasion == "casual":
#         return "Pizza, snacks, and drinks."
#     elif occasion == "formal":
#         return "3-course dinner with wine and dessert."
#     elif occasion == "superhero":
#         return "Buffet with high-energy and healthy food."
#     else:
#         return "Custom menu for the butler."
# agent = CodeAgent(tools=[suggest_menu], model=InferenceClientModel())

# agent.run("Prepare a food combination for a casual party for a superhero batman.")

agent = CodeAgent(tools=[], model=InferenceClientModel(), additional_authorized_imports=['datetime'])

agent.run(
    """
    Alfred needs to prepare for the party. Here are the tasks:
    1. Prepare the drinks - 30 minutes
    2. Decorate the mansion - 60 minutes
    3. Set up the menu - 45 minutes
    4. Prepare the music and playlist - 45 minutes

    If we start right now, at what time will the party be ready?
    """
)