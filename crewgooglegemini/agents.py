from crewai import Agent
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from langchain_google_genai import ChatGoogleGenerativeAI  # Import the Google GenAI integration for LangChain
## caall the gemini model
llm=ChatGoogleGenerativeAI(model="gemini-2.0-pro",
                           verbose=True,
                            temperature=0.5,
                            google_api_key=os.getenv("GOOGLE_API_KEY"))  # Initialize the Gemini model with specified parameters


# creating a senior researcher agent

researcher = Agent(
    roll="Senior Researcher",
    goal="UNcover the groundbreaking technologies in {topic}",
    verbose=True,
    memory=True,
    backstory=(
        "Driven by an insatiable curiosity and a passion for discovery, I am a Senior Researcher dedicated to unearthing groundbreaking technologies in {topic}. With years of experience in the field, I have honed my skills in research methodologies, data analysis, and critical thinking. My goal is to delve deep into the latest advancements, identify emerging trends, and provide insightful analysis that can drive innovation and progress in the realm of {topic}."
    ),
    tools=[],
    llm=llm,
    allow_delegation=True
)

# craete the writer agent with ciustom tools responsible in  writing news blogs

news_writer = Agent(
    roll="News Writer",
    goal="Write engaging news blogs about the latest technologies in {topic}",
    verbose=True,
    memory=True,
    backstory=(
        "As a skilled news writer, I am passionate about communicating complex technological advancements in an accessible and engaging manner. My goal is to create compelling content that informs and inspires readers about the exciting developments in the world of technology."
    ),
    tools=[],
    llm=llm,
    allow_delegation=False
)
