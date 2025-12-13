#from helpers.config import get_settings
from helpers.config import get_settings
from crewai import LLM
from llm.clients import deepseek_general_llm


settings = get_settings()

print("Settings loaded successfully:")
print(f"Generation Model ID: {settings.GENERATION_MODEL_ID}")
print(f"DeepSeek API URL: {settings.DEEPSEEK_API_URL}")
print(f"Generation Default Temperature: {settings.GENERATION_DAFAULT_TEMPERATURE}") 
print(f"Generation Default Max Tokens: {settings.GENERATION_DAFAULT_MAX_TOKENS}")
print(f"API KEY : {settings.DEEPSEEK_API_KEY}")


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
        print("the type of llm retirned is :", type(deepseek_llm) )
        return response

    except Exception as e:
        raise Exception(f"An error occurred while testing LLM calls: {e}")




def llm_calling_2():
    """
    Test LLM calls used in the crew.
    """
    try:
        response = deepseek_general_llm.call(
            "Provide a brief summary of the benefits of using multi-agent systems in software development."
        )
        print(response)
        return response

    except Exception as e:
        raise Exception(f"An error occurred while testing LLM calls: {e}")

llm_calling_2()

print("LLM calling 2 executed successfully.")
print("---------------------------------------------------")
print("the type of llm retirned is :", type(deepseek_general_llm) )
llm_calling()
print("LLM calling executed successfully.")

