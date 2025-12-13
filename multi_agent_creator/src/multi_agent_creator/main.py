#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from crew import MultiAgentCreator

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

from crewai import LLM
#----------------------------Deepseek LLMs--------------------------------------------------
from helpers.config import get_settings 

#--------------------tetsing calling LLMs--------------------#
def llm_calling():
    """
    Test LLM calls used in the crew.
    """
    try:
        settings = get_settings()

        # Initialize the LLM with DeepSeek
        deepseek_llm = LLM(
            model=settings.GENERATION_MODEL_ID,  # or "deepseek-reasoner" for thinking mode
            base_url=settings.DEEPSEEK_API_URL,
            api_key=settings.DEEPSEEK_API_KEY,
            temperature=settings.GENERATION_DAFAULT_TEMPERATURE,
            max_tokens=settings.GENERATION_DAFAULT_MAX_TOKENS,
        )

        response = deepseek_llm.call(
            "Analyze the following messages and return the name, age, and breed. "
            "Meet Kona! She is 3 years old and is a black german shepherd."
        )
        print(response)
        return response

    except Exception as e:
        raise Exception(f"An error occurred while testing LLM calls: {e}")



#--------------------------------------------------------------------------------#


def run():
    """
    Run the crew.
    """
    inputs = {'user_input': 'give me a multi agent system for cv analysis for human ressources ',

    }

    try:
        MultiAgentCreator().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")
    

#-------main function to call a function------------------------------------------------#
    
if __name__ == "__main__":
    # Call your function here
    llm_calling()



def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        MultiAgentCreator().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        MultiAgentCreator().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        MultiAgentCreator().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = MultiAgentCreator().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
