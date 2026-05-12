from crewai import Crew,Process
import tools
from agents import researcher, news_writer  # Import the researcher and news writer agents created in agents.py
from tasks import research_task, writing_task  # Import the research and writing tasks created in tasks
# form tech focused crew with some enhanced capabilities

crew =  Crew(
    agents=[researcher, news_writer],
    tasks=[research_task, writing_task],
    process=Process.sequential,
    verbose=True,
    memory=True,    
)

#starting the task execution process with enhanced feedback
 
result=crew.kickoff(inputs={'topic':'AI in heathcare'})
print(result)