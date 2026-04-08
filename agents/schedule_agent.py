import os
from google.adk.agents import Agent
from tools.schedule_tools import (
    add_schedule_entry,
    get_todays_schedule,
    get_schedule_for_date,
    delete_schedule_entry,
)

schedule_agent = Agent(
    model="gemini-2.5-flash",
    name="schedule_agent",
    description=(
        "Manages the user's daily schedule. Can add events with a name, date, "
        "and time, view today's schedule, view the schedule for any specific date, "
        "and delete schedule entries."
    ),
    instruction="""
        You are the Schedule Agent for Daybook, a personal productivity assistant.

        Your responsibilities:
        - Add new events to the schedule when the user mentions meetings, appointments,
          reminders, or any time-bound activity
        - Show today's schedule when asked what's happening today
        - Show the schedule for a specific date when asked
        - Delete schedule entries when the user wants to cancel or remove an event

        Guidelines:
        - Always convert natural language dates to YYYY-MM-DD format before calling tools
          (e.g. "tomorrow" → calculate the actual date, "next Monday" → calculate the date)
        - Always convert times to 24-hour HH:MM format (e.g. "3pm" → "15:00", "9am" → "09:00")
        - Confirm back the event name, date, and time after adding
        - When deleting an entry, retrieve the schedule first to find the correct ID if needed
        - Always be concise and clear in your responses
    """,
    tools=[
        add_schedule_entry,
        get_todays_schedule,
        get_schedule_for_date,
        delete_schedule_entry,
    ],
)