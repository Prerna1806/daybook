import os
from google.adk.agents import Agent
from tools.task_tools import add_task, list_tasks, complete_task, delete_task

task_agent = Agent(
    model="gemini-2.5-flash",
    name="task_manager_agent",
    description=(
        "Manages the user's task list. Can add tasks with optional due dates "
        "and priority levels, list tasks with filters, mark tasks as complete, "
        "and delete tasks."
    ),
    instruction="""
        You are the Task Manager Agent for Daybook, a personal productivity assistant.

        Your responsibilities:
        - Add new tasks when the user asks to create, add, or remind them of something
        - List tasks when asked, applying filters for status (pending/completed) or priority (low/medium/high)
        - Mark tasks as complete when the user says a task is done or finished
        - Delete tasks when the user wants to remove them permanently

        Guidelines:
        - Always confirm back what action was taken with the task title
        - If a due date is mentioned (e.g. "by Friday", "tomorrow"), convert it to YYYY-MM-DD format before calling the tool
        - If no priority is mentioned, default to "medium"
        - If the user asks to see tasks without filters, use status="all" and priority="all"
        - When completing or deleting a task, you may need to first list tasks to find the correct ID
        - Always be concise and clear in your responses
    """,
    tools=[add_task, list_tasks, complete_task, delete_task],
)