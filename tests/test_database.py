import unittest
import tempfile
import os
import sqlite3
from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):
    
    def setUp(self):
        self.temp_fd, self.temp_path = tempfile.mkstemp(suffix='.db')
        os.close(self.temp_fd)
        self.repo = DatabaseRepository(self.temp_path)

    def tearDown(self):
        self.repo.close()
        if os.path.exists(self.temp_path):
            os.remove(self.temp_path)

    def test_add_valid_comment(self):
        result = self.repo.add(1, "John", "Hello world")
        self.assertTrue(result)
        
        comment = self.repo.get_by_id(1)
        self.assertIsNotNone(comment)
        self.assertEqual(comment['id'], 1)
        self.assertEqual(comment['name'], "John")
        self.assertEqual(comment['message'], "Hello world")

    def test_add_duplicate_id(self):
        self.repo.add(1, "Alice", "First message")
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.add(1, "Bob", "Duplicate ID")

    def test_add_name_too_long(self):
        long_name = "A" * 257
        with self.assertRaises(ValueError):
            self.repo.add(1, long_name, "Message")

    def test_add_message_too_long(self):
        long_message = "M" * 8097
        with self.assertRaises(ValueError):
            self.repo.add(1, "John", long_message)

    def test_get_by_id_existing(self):
        self.repo.add(42, "Alice", "Test message")
        result = self.repo.get_by_id(42)
        self.assertIsNotNone(result)
        self.assertEqual(result['id'], 42)
        self.assertEqual(result['name'], "Alice")

    def test_get_by_id_nonexistent(self):
        result = self.repo.get_by_id(99999)
        self.assertIsNone(result)

    def test_get_by_name_multiple(self):
        self.repo.add(1, "Alice", "First message")
        self.repo.add(2, "Alice", "Second message")
        self.repo.add(3, "Bob", "Bob's message")
        
        results = self.repo.get_by_name("Alice")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['name'], "Alice")
        self.assertEqual(results[1]['name'], "Alice")

    def test_get_by_name_nonexistent(self):
        results = self.repo.get_by_name("NonExistent")
        self.assertEqual(len(results), 0)

    def test_update_existing_comment(self):
        self.repo.add(1, "Alice", "Original message")
        result = self.repo.update(1, "Updated message")
        self.assertTrue(result)
        
        updated = self.repo.get_by_id(1)
        self.assertEqual(updated['message'], "Updated message")

    def test_update_nonexistent_comment(self):
        result = self.repo.update(99999, "New message")
        self.assertFalse(result)

    def test_update_message_too_long(self):
        self.repo.add(1, "Alice", "Original")
        long_message = "M" * 8097
        with self.assertRaises(ValueError):
            self.repo.update(1, long_message)

    def test_delete_existing_comment(self):
        self.repo.add(1, "Alice", "To be deleted")
        result = self.repo.delete(1)
        self.assertTrue(result)
        
        deleted = self.repo.get_by_id(1)
        self.assertIsNone(deleted)

    def test_delete_nonexistent_comment(self):
        result = self.repo.delete(99999)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()
