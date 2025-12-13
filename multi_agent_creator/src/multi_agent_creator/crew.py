from crewai import Agent, Crew, Process, Task, LLM  
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
#from llm.clients import deepseek_general_llm, deepseek_reasoning_llm



# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators


from helpers.config import get_settings
settings = get_settings()

# Initialize the LLM with DeepSeek
deepseek_llm = LLM(
            model=settings.GENERATION_MODEL_ID,  # or "deepseek-reasoner" for thinking mode
            base_url=settings.DEEPSEEK_API_URL,
            api_key=settings.DEEPSEEK_API_KEY,
            temperature=settings.GENERATION_DAFAULT_TEMPERATURE,
            max_tokens=settings.GENERATION_DAFAULT_MAX_TOKENS,
        )


#-----------------------------Crew Definition-----------------------------------------------

@CrewBase
class MultiAgentCreator():
    """MultiAgentCreator crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def planning_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['planning_strategist'], # type: ignore[index]
            verbose=True,
            llm=deepseek_llm  # Using the reasoning LLM for strategic planning
        )

    @agent
    def system_architect(self) -> Agent:
        return Agent(
            config=self.agents_config['system_architect'], # type: ignore[index]
            verbose=True,
            llm=deepseek_llm,  # Using the general LLM for design tasks
        )
    
    @agent
    def code_developer(self) -> Agent:
        return Agent(
            config=self.agents_config['code_developer'], # type: ignore[index]
            verbose=True,
            llm=deepseek_llm,  # Using the coder LLM for coding tasks
        )
    
    @agent
    def qa_engineer(self) -> Agent:
        return Agent(
            config=self.agents_config['qa_engineer'], # type: ignore[index]
            verbose=True,
            llm=deepseek_llm,  # Using the general LLM for QA tasks
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planning_task'], # type: ignore[index]
        )

    @task
    def design_task(self) -> Task:
        return Task(
            config=self.tasks_config['design_task'], # type: ignore[index]
        )
    
    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config['coding_task'], # type: ignore[index]
        )

    @task
    def qa_task(self) -> Task:
        return Task(
            config=self.tasks_config['qa_task'], # type: ignore[index]
        )
    @crew
    def crew(self) -> Crew:
        """Creates the MultiAgentCreator crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            tracing=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )

