import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import tool  # Import the search tool from tools.py

# Load environment variables from .env
load_dotenv()

# Initialize Gemini model using CrewAI's LLM wrapper
llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.5
)

# Create the Senior Researcher Agent
researcher = Agent(
    role="Senior Researcher",
    goal="Uncover the groundbreaking technologies in {topic}",
    verbose=True,
    memory=False,
    backstory=(
        "Driven by an insatiable curiosity and a passion for discovery, "
        "I am a Senior Researcher dedicated to unearthing groundbreaking "
        "technologies in {topic}. With years of experience in research, "
        "data analysis, and critical thinking, I identify emerging trends "
        "and provide insights that drive innovation."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True
)

# Create the News Writer Agent
news_writer = Agent(
    role="News Writer",
    goal="Write engaging news blogs about the latest technologies in {topic}",
    verbose=True,
    memory=False,
    backstory=(
        "As a skilled technology journalist, I specialize in transforming "
        "complex technological advancements into engaging and accessible "
        "articles that inform and inspire readers."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=False
)