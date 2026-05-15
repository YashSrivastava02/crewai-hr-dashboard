import os
from crewai import Agent, Crew, Task
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("MODEL")

# Set up Gemini API key
genai.configure(api_key=GEMINI_API_KEY)
# If you need to specify a model, do so when making requests, not in the constructor
model = genai.GenerativeModel()

# Agent definitions

cleaner = Agent(
    role="Data Cleaner",
    goal="Clean and validate HR data for analysis",
    backstory="An expert in HR data hygiene, always ensuring the data is ready for analysis.",
)


analyst = Agent(
    role="Trend Analyst",
    goal="Analyze HR data and detect trends",
    backstory="A data scientist who loves finding patterns and trends in HR datasets.",
)


reporter = Agent(
    role="HR Reporter",
    goal="Generate actionable HR insights and recommendations",
    backstory="A seasoned HR professional who translates analytics into clear, actionable reports.",
)


crew = Crew(
    agents=[cleaner, analyst, reporter],
    tasks=[
        Task(
            agent=cleaner,
            description="Clean uploaded HR data.",
            expected_output="A cleaned HR data file or DataFrame.",
        ),
        Task(
            agent=analyst,
            description="Analyze department-wise stats and trends.",
            expected_output="A dictionary of department-wise HR statistics.",
        ),
        Task(
            agent=reporter,
            description="Summarize findings and suggest HR actions.",
            expected_output="A summary report with actionable HR insights and recommendations.",
        ),
    ],
)


def run_crew_workflow(file_path):
    result = crew.kickoff(inputs={"file_path": file_path})
    return result
