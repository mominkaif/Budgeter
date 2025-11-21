from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List


@CrewBase
class Budgeter():
    """Budgeter crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    def __init__(self):
        # Use GROQ LLM for all agents
        self.llm = LLM(
            model="groq/openai/gpt-oss-120b",
            temperature=0.3
        )

    # ---------------------------------------------------------
    #                     AGENTS
    # ---------------------------------------------------------

    @agent
    def transaction_categorizer(self) -> Agent:
        return Agent(
            config=self.agents_config["transaction_categorizer"],
            llm=self.llm,
            verbose=True,
			memory=True,
        )
    
    @agent
    def budget_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config["budget_analyzer"],
            llm=self.llm,
            verbose=True,
			memory=True,
        )
    '''
    @agent
    def advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["advisor"],
            llm=self.llm,
            verbose=False
        )
    '''
    # ---------------------------------------------------------
    #                     TASKS
    # ---------------------------------------------------------

    @task
    def categorize_transactions_task(self) -> Task:
        return Task(
            config=self.tasks_config["categorize_transactions_task"],
            agent=self.transaction_categorizer()
        )
    
    @task
    def analyze_budget_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_budget_task"],
            agent=self.budget_analyzer(),
            output_file="budget.md"
        )
    '''
    @task
    def advisor_output_task(self) -> Task:
        return Task(
            config=self.tasks_config["advisor_output_task"],
            output_file="advice.md"
        )
    '''
    # ---------------------------------------------------------
    #                      CREW
    # ---------------------------------------------------------

    @crew
    def crew(self) -> Crew:
        """Creates the Budgeter crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,  # Good for 1 → 2 → 3 flow
            verbose=True
        )