"""QA crew: test case generator agent + reviewer agent."""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

from crewai_qa_poc.tools.requirement_file_tool import ReadRequirementFileTool


@CrewBase
class CrewaiQaPocCrew:
    """Crew that generates test cases from a requirement and reviews them."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self, requirement_file_path: str = ""):
        """Optional: pass the requirement file path so the tool can use it if the LLM omits the path argument."""
        self._requirement_file_path = (requirement_file_path or "").strip()

    @agent
    def qa_analyst(self) -> Agent:
        tool = ReadRequirementFileTool(default_path=self._requirement_file_path)
        return Agent(
            config=self.agents_config["qa_analyst"],
            verbose=True,
            tools=[tool],
        )

    @agent
    def qa_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config["qa_reviewer"],
            verbose=True,
        )

    @task
    def generate_test_cases_task(self) -> Task:
        return Task(config=self.tasks_config["generate_test_cases_task"])

    @task
    def review_test_cases_task(self) -> Task:
        return Task(config=self.tasks_config["review_test_cases_task"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
