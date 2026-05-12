from dotenv import load_dotenv
import os
from crewai_tools import SerperDevTool

# Load variables from .env
load_dotenv()

# Set Serper API key from your .env file
os.environ["SERPER_API_KEY"] = os.getenv("GOOGLE_SEARCH_KEY")

# Create the search tool
tool = SerperDevTool()