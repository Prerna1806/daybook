import os
import aiosqlite
from datetime import datetime, date

DB_PATH = os.getenv("DB_PATH", "/data/daybook.db")

async def add_schedule_entry(event_name: str, event_date: str, event_time: str) -> str:
    """Add a schedule event. Args: event_name, event_date (YYYY-MM-DD), event_time (HH:MM)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute(
                "INSERT INTO schedule (event_name, event_date, event_time, created_at) VALUES (?, ?, ?, ?)",
                (event_name, event_date, event_time, datetime.now().isoformat())
            )
            await db.commit()
        return f"✅ Scheduled: '{event_name}' on {event_date} at {event_time}."
    except Exception as e:
        return f"❌ Failed to add schedule entry: {str(e)}"

async def get_todays_schedule() -> str:
    """Get today's schedule."""
    try:
        today = date.today().isoformat()
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT id, event_name, event_time FROM schedule WHERE event_date = ? ORDER BY event_time ASC",
                (today,)
            ) as cursor:
                rows = await cursor.fetchall()
        if not rows:
            return f"📅 No events scheduled for today ({today})."
        lines = [f"📅 Today's Schedule ({today}):"]
        for row in rows:
            lines.append(f"  [{row['id']}] {row['event_time']} — {row['event_name']}")
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Failed to get today's schedule: {str(e)}"

async def get_schedule_for_date(event_date: str) -> str:
    """Get schedule for a specific date. Args: event_date (YYYY-MM-DD)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT id, event_name, event_time FROM schedule WHERE event_date = ? ORDER BY event_time ASC",
                (event_date,)
            ) as cursor:
                rows = await cursor.fetchall()
        if not rows:
            return f"📅 No events scheduled for {event_date}."
        lines = [f"📅 Schedule for {event_date}:"]
        for row in rows:
            lines.append(f"  [{row['id']}] {row['event_time']} — {row['event_name']}")
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Failed to get schedule: {str(e)}"

async def delete_schedule_entry(entry_id: int) -> str:
    """Delete a schedule entry. Args: entry_id (integer)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("DELETE FROM schedule WHERE id = ?", (entry_id,))
            await db.commit()
        return f"🗑️ Schedule entry {entry_id} deleted."
    except Exception as e:
        return f"❌ Failed to delete schedule entry: {str(e)}"
