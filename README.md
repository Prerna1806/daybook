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

## Project Structure

```
daybook/
├── agent.py                  # Primary orchestrator
├── agents/
│   ├── task_agent.py         # Task Manager Agent
│   ├── notes_agent.py        # Notes Agent
│   └── schedule_agent.py     # Schedule Agent
├── tools/
│   ├── task_tools.py         # Task CRUD operations
│   ├── notes_tools.py        # Notes CRUD operations
│   ├── schedule_tools.py     # Schedule CRUD operations
│   └── filesystem_tools.py   # Daily summary export
├── db.py                     # Database initializer
├── tools.yaml                # MCP Toolbox configuration
├── requirements.txt          # Python dependencies
└── .env.example              # Environment variable template
```


