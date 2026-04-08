import os
import aiosqlite
from datetime import datetime

DB_PATH = os.getenv("DB_PATH", "/data/daybook.db")

async def add_task(title: str, due_date: str = "", priority: str = "medium") -> str:
    """Add a new task. Args: title, due_date (YYYY-MM-DD), priority (low/medium/high)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute(
                "INSERT INTO tasks (title, due_date, priority, status, created_at) VALUES (?, ?, ?, 'pending', ?)",
                (title, due_date, priority, datetime.now().isoformat())
            )
            await db.commit()
        due_str = f" (due {due_date})" if due_date else ""
        return f"✅ Task added: '{title}'{due_str} with {priority} priority."
    except Exception as e:
        return f"❌ Failed to add task: {str(e)}"

async def list_tasks(status: str = "all", priority: str = "all") -> str:
    """List tasks. Args: status (pending/completed/all), priority (low/medium/high/all)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            query = """SELECT id, title, due_date, priority, status FROM tasks
                      WHERE (? = 'all' OR status = ?)
                        AND (? = 'all' OR priority = ?)
                      ORDER BY created_at DESC"""
            async with db.execute(query, (status, status, priority, priority)) as cursor:
                rows = await cursor.fetchall()
        if not rows:
            return "📋 No tasks found."
        lines = ["📋 Tasks:"]
        for row in rows:
            due = f" | Due: {row['due_date']}" if row['due_date'] else ""
            lines.append(f"  [{row['id']}] {row['title']} | {row['priority'].upper()} | {row['status'].capitalize()}{due}")
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Failed to list tasks: {str(e)}"

async def complete_task(task_id: int) -> str:
    """Mark a task as completed. Args: task_id (integer)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("UPDATE tasks SET status = 'completed' WHERE id = ?", (task_id,))
            await db.commit()
        return f"✅ Task {task_id} marked as completed."
    except Exception as e:
        return f"❌ Failed to complete task: {str(e)}"

async def delete_task(task_id: int) -> str:
    """Delete a task permanently. Args: task_id (integer)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            await db.commit()
        return f"🗑️ Task {task_id} deleted."
    except Exception as e:
        return f"❌ Failed to delete task: {str(e)}"
