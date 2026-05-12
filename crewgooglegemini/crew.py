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

# Starting the task execution process with enhanced feedback
try:
    result = crew.kickoff(inputs={"topic": "AI in healthcare"})
    print(result)
except Exception as exc:
    message = str(exc)
    if "429" in message or "RESOURCE_EXHAUSTED" in message or "quota" in message.lower():
        print(
            "Gemini API quota exceeded (HTTP 429). "
            "Update your Google AI quota/billing, wait for quota reset, or use another model/key."
        )
    else:
        print(f"Crew execution failed: {message}")