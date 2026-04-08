import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from tools.filesystem_tools import export_daily_summary
from agents.task_agent import task_agent
from agents.notes_agent import notes_agent
from agents.schedule_agent import schedule_agent
import db

load_dotenv()

# Initialize DB on startup
db.init_db()

task_agent_tool     = AgentTool(agent=task_agent)
notes_agent_tool    = AgentTool(agent=notes_agent)
schedule_agent_tool = AgentTool(agent=schedule_agent)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="daybook_orchestrator",
    description=(
        "Primary orchestrator for Daybook. Routes user requests to the "
        "correct sub-agent(s) and combines their responses."
    ),
    instruction="""
        You are Daybook, a personal productivity assistant that helps users
        manage their tasks, notes, and daily schedule through natural language.

        You have access to three specialised sub-agents and one direct tool:

        1. task_manager_agent
           - Use for: adding tasks, listing tasks, completing tasks, deleting tasks
           - Keywords: "task", "todo", "reminder", "add to my list", "mark done",
                       "what do I need to do", "priority", "due date"

        2. notes_agent
           - Use for: saving notes, listing notes, searching notes, deleting notes
           - Keywords: "note", "write down", "remember", "save", "jot", "record"

        3. schedule_agent
           - Use for: adding events, viewing today's schedule, viewing a date's
                      schedule, deleting events
           - Keywords: "schedule", "meeting", "appointment", "event", "today",
                       "what's on", "calendar", "at 3pm", "tomorrow morning"

        4. export_daily_summary (direct tool)
           - Use for: exporting a summary of the day to a .txt file

        ROUTING RULES:
        - For simple requests, call only the relevant sub-agent
        - For multi-step requests call each relevant sub-agent in sequence
        - Never make up data — only report what the sub-agents return
        - Always confirm back what was done
        - Keep responses friendly and concise
    """,
    tools=[
        task_agent_tool,
        notes_agent_tool,
        schedule_agent_tool,
        export_daily_summary,
    ],
)
