import sqlite3
from typing import Optional, List, Dict


class DatabaseRepository:
    """Репозиторий для работы с базой данных комментариев форума."""
    
    def __init__(self, db_path: str = "comments.db"):
        """
        Инициализация репозитория.
        
        Args:
            db_path: путь к файлу БД или ':memory:' для тестов
        """
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()
    
    def _create_table(self):
        """Создаёт таблицу comments, если она не существует."""
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL CHECK(length(name) <= 256),
                message TEXT NOT NULL CHECK(length(message) <= 8096)
            )
        """)
        self.connection.commit()
    
    def get_by_id(self, comment_id: int) -> Optional[tuple]:
        """
        Получить комментарий по ID.
        
        Args:
            comment_id: ID комментария
            
        Returns:
            Кортеж (id, name, message) или None
            
        Raises:
            ValueError: если comment_id отрицательный
        """
        if comment_id < 1:
            raise ValueError("comment_id должен быть положительным числом")
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, message FROM comments WHERE id = ?", (comment_id,))
        row = cursor.fetchone()
        
        return row
    
    def get_by_name(self, username: str) -> List[tuple]:
        """
        Получить все комментарии пользователя.
        
        Args:
            username: имя пользователя
            
        Returns:
            Список кортежей (id, name, message)
            
        Raises:
            ValueError: если username пустой
        """
        if not username or len(username) == 0:
            raise ValueError("username не может быть пустым")
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, message FROM comments WHERE name = ?", (username,))
        rows = cursor.fetchall()
        
        return rows
    
    def add(self, username: str, message: str) -> int:
        """
        Добавить новый комментарий.
        
        Args:
            username: имя пользователя (макс. 256 символов)
            message: текст сообщения (макс. 8096 символов)
            
        Returns:
            ID созданного комментария
            
        Raises:
            ValueError: при некорректных данных
        """
        if not isinstance(username, str) or len(username) == 0:
            raise ValueError("Name не может быть пустым")
        
        if len(username) > 256:
            raise ValueError("Name не может быть длиннее 256 символов")
        
        if not isinstance(message, str) or len(message) == 0:
            raise ValueError("Message не может быть пустым")
        
        if len(message) > 8096:
            raise ValueError("Message не может быть длиннее 8096 символов")
        
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO comments (name, message) VALUES (?, ?)",
            (username, message)
        )
        self.connection.commit()
        return cursor.lastrowid
    
    def update(self, comment_id: int, username: str, new_message: str) -> bool:
        """
        Обновить комментарий.
        
        Args:
            comment_id: ID комментария
            username: новое имя пользователя
            new_message: новый текст сообщения
            
        Returns:
            True при успехе, False если комментарий не найден
            
        Raises:
            ValueError: при некорректных данных
        """
        if not isinstance(username, str) or len(username) == 0:
            raise ValueError("Name не может быть пустым")
        
        if len(username) > 256:
            raise ValueError("Name не может быть длиннее 256 символов")
        
        if not isinstance(new_message, str) or len(new_message) == 0:
            raise ValueError("Message не может быть пустым")
        
        if len(new_message) > 8096:
            raise ValueError("Message не может быть длиннее 8096 символов")
        
        cursor = self.connection.cursor()
        cursor.execute(
            "UPDATE comments SET name = ?, message = ? WHERE id = ?",
            (username, new_message, comment_id)
        )
        self.connection.commit()
        
        return cursor.rowcount > 0
    
    def delete(self, comment_id: int) -> bool:
        """
        Удалить комментарий по ID.
        
        Args:
            comment_id: ID комментария
            
        Returns:
            True при успехе, False если комментарий не найден
            
        Raises:
            ValueError: если comment_id отрицательный
        """
        if comment_id < 1:
            raise ValueError("comment_id должен быть положительным числом")
        
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
        self.connection.commit()
        
        return cursor.rowcount > 0
    
    def close(self):
        """Закрыть соединение с БД."""
        self.connection.close()
