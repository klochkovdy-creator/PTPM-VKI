import sqlite3
from typing import Optional, List, Dict


class DatabaseRepository:
    
    def __init__(self, db_path: str = "comments.db"):
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()
    
    def _create_table(self):
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL CHECK(length(name) <= 256),
                message TEXT NOT NULL CHECK(length(message) <= 8096)
            )
        """)
        self.connection.commit()
    
    def get_by_id(self, comment_id: int) -> Optional[Dict]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, message FROM comments WHERE id = ?", (comment_id,))
        row = cursor.fetchone()
        
        if row:
            return {"id": row[0], "name": row[1], "message": row[2]}
        return None
    
    def get_by_name(self, username: str) -> List[Dict]:
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, message FROM comments WHERE name = ?", (username,))
        rows = cursor.fetchall()
        
        return [{"id": row[0], "name": row[1], "message": row[2]} for row in rows]
    
    def add(self, comment_id: int, username: str, message: str) -> bool:
        if not isinstance(comment_id, int):
            raise ValueError("comment_id должен быть целым числом")
        
        if not isinstance(username, str) or len(username) == 0:
            raise ValueError("username должен быть непустой строкой")
        
        if len(username) > 256:
            raise ValueError("username не может быть длиннее 256 символов")
        
        if not isinstance(message, str) or len(message) == 0:
            raise ValueError("message должен быть непустой строкой")
        
        if len(message) > 8096:
            raise ValueError("message не может быть длиннее 8096 символов")
        
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
            (comment_id, username, message)
        )
        self.connection.commit()
        return True
    
    def update(self, comment_id: int, new_message: str) -> bool:
        if not isinstance(new_message, str) or len(new_message) == 0:
            raise ValueError("new_message должен быть непустой строкой")
        
        if len(new_message) > 8096:
            raise ValueError("new_message не может быть длиннее 8096 символов")
        
        cursor = self.connection.cursor()
        cursor.execute(
            "UPDATE comments SET message = ? WHERE id = ?",
            (new_message, comment_id)
        )
        self.connection.commit()
        
        return cursor.rowcount > 0
    
    def delete(self, comment_id: int) -> bool:
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.connection.commit()
        
        return cursor.rowcount > 0
    
    def close(self):
        self.connection.close()
