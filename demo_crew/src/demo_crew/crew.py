import os
import requests
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.tools import tool


@tool("Scrape.ly Web Scraper")
def scrape_web_with_scrapely(target_url: str) -> str:
    """Scrapes clean web data or markdown from a target URL using the Scrape.ly API."""
    api_key = os.getenv("SCRAPELY_API_KEY")
    if not api_key:
        return "Error: SCRAPELY_API_KEY environment variable is not set."

    try:
        response = requests.post(
            "https://api.scrape.ly/v1/scrape",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={"url": target_url, "format": "markdown"},
            timeout=30,
        )
        response.raise_for_status()
        return response.text
    except requests.RequestException as exc:
        return f"Scrape.ly request failed: {exc}"


@CrewBase
class DemoCrew():
    """Scrape.ly powered CrewAI template for web data extraction and reporting."""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            tools=[scrape_web_with_scrapely],
            verbose=True,
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'],
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'],
            output_file='report.md',
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Scrape.ly DemoCrew crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
