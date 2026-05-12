from crewai import Task
from tools import tool  # Import the custom tool for Google search functionality
from agents import researcher, news_writer  # Import the researcher and news writer agents created in agents.py
# research task
research_task = Task(
    name="Research Task",   
    description="Conduct in-depth research on the latest technologies in {topic} and provide a comprehensive report.",
    input_variables=["topic"],  
    output_variables=["research_report"],
    expected_output="A detailed research report outlining the latest technologies in {topic}, including key findings, trends, and insights.",
    tools=[tool],  # Include the custom tool for Google search functionality
    agent=researcher,
    verbose=True
)


# writing task

writing_task = Task(
    name="Writing Task",    
    description="Write an engaging news blog about the latest technologies in {topic} based on the research report.",
    input_variables=["topic", "research_report"],
    output_variables=["news_blog"],
    expected_output="An engaging news blog that effectively communicates the latest technologies in {topic} based on the research report, highlighting key findings and insights in an accessible manner.",
    tools=[tool],  # Include the custom tool for Google search functionality
    agent=news_writer,
    verbose=True,
    output_file="news_blog.txt"  # Specify the output file for the news blog
)