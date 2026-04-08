# Daybook — AI Personal Productivity Assistant

Daybook is a natural language personal management system built with Google ADK.
Users can manage tasks, notes, and daily schedule through simple conversational prompts.

## Architecture

- **Primary Orchestrator** — routes user intent to the correct sub-agent
- **Task Manager Agent** — add, list, complete, delete tasks
- **Notes Agent** — create, search, delete notes
- **Schedule Agent** — add events, view schedule, delete entries
- **SQLite Database** — persistent storage via aiosqlite

## Tech Stack

| Layer | Technology |
|-------|-----------|
| AI Framework | Google ADK |
| AI Model | Gemini 2.5 Flash via Vertex AI |
| Database | SQLite via aiosqlite |
| Deployment | Google Cloud Run |
| Language | Python 3.12 |


