import os
import aiosqlite
from datetime import datetime

DB_PATH = os.getenv("DB_PATH", "/data/daybook.db")

async def add_note(title: str, content: str) -> str:
    """Create a new note. Args: title, content."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute(
                "INSERT INTO notes (title, content, created_at) VALUES (?, ?, ?)",
                (title, content, datetime.now().isoformat())
            )
            await db.commit()
        return f"✅ Note saved: '{title}'."
    except Exception as e:
        return f"❌ Failed to add note: {str(e)}"

async def list_notes() -> str:
    """List all notes."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT id, title, content, created_at FROM notes ORDER BY created_at DESC") as cursor:
                rows = await cursor.fetchall()
        if not rows:
            return "📝 No notes found."
        lines = ["📝 Notes:"]
        for row in rows:
            preview = row['content'][:60] + "..." if len(row['content']) > 60 else row['content']
            lines.append(f"  [{row['id']}] {row['title']}\n       {preview}")
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Failed to list notes: {str(e)}"

async def search_notes(keyword: str) -> str:
    """Search notes by keyword. Args: keyword."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT id, title, content FROM notes WHERE title LIKE ? OR content LIKE ? ORDER BY created_at DESC",
                (f"%{keyword}%", f"%{keyword}%")
            ) as cursor:
                rows = await cursor.fetchall()
        if not rows:
            return f"🔍 No notes found matching '{keyword}'."
        lines = [f"🔍 Notes matching '{keyword}':"]
        for row in rows:
            preview = row['content'][:60] + "..." if len(row['content']) > 60 else row['content']
            lines.append(f"  [{row['id']}] {row['title']}\n       {preview}")
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Failed to search notes: {str(e)}"

async def delete_note(note_id: int) -> str:
    """Delete a note permanently. Args: note_id (integer)."""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            await db.commit()
        return f"🗑️ Note {note_id} deleted."
    except Exception as e:
        return f"❌ Failed to delete note: {str(e)}"
