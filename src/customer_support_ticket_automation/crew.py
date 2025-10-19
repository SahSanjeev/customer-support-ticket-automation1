import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool
)






@CrewBase
class CustomerSupportTicketAutomationCrew:
    """CustomerSupportTicketAutomation crew"""

    
    @agent
    def ticket_analyzer(self) -> Agent:

        
        return Agent(
            config=self.agents_config["ticket_analyzer"],
            
            
            tools=[
				FileReadTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4.1",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def pattern_recognition_specialist(self) -> Agent:

        
        return Agent(
            config=self.agents_config["pattern_recognition_specialist"],
            
            
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4.1",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def response_generator(self) -> Agent:

        
        return Agent(
            config=self.agents_config["response_generator"],
            
            
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4.1",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def support_report_coordinator(self) -> Agent:

        
        return Agent(
            config=self.agents_config["support_report_coordinator"],
            
            
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4.1",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def analyze_support_tickets(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_support_tickets"],
            markdown=False,
            
            
        )
    
    @task
    def identify_common_issues(self) -> Task:
        return Task(
            config=self.tasks_config["identify_common_issues"],
            markdown=False,
            
            
        )
    
    @task
    def generate_response_suggestions(self) -> Task:
        return Task(
            config=self.tasks_config["generate_response_suggestions"],
            markdown=False,
            
            
        )
    
    @task
    def create_support_summary_report(self) -> Task:
        return Task(
            config=self.tasks_config["create_support_summary_report"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the CustomerSupportTicketAutomation crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
