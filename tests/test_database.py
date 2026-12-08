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
        comment_id = self.repo.add("John", "Hello world")
        self.assertIsNotNone(comment_id)
        self.assertIsInstance(comment_id, int)
        self.assertGreater(comment_id, 0)

    def test_add_multiple_comments(self):
        id1 = self.repo.add("Alice", "First message")
        id2 = self.repo.add("Bob", "Second message")
        self.assertNotEqual(id1, id2)
        self.assertEqual(id2, id1 + 1)

    def test_add_name_too_long(self):
        long_name = "A" * 257
        with self.assertRaises(ValueError) as context:
            self.repo.add(long_name, "Message")
        self.assertIn("Name", str(context.exception))

    def test_add_message_too_long(self):
        long_message = "M" * 8097
        with self.assertRaises(ValueError) as context:
            self.repo.add("John", long_message)
        self.assertIn("Message", str(context.exception))

    def test_add_empty_name(self):
        with self.assertRaises(ValueError) as context:
            self.repo.add("", "Message")
        self.assertIn("Name", str(context.exception))

    def test_add_empty_message(self):
        with self.assertRaises(ValueError) as context:
            self.repo.add("John", "")
        self.assertIn("Message", str(context.exception))

    def test_get_by_id_existing(self):
        comment_id = self.repo.add("Alice", "Test message")
        result = self.repo.get_by_id(comment_id)
        self.assertIsNotNone(result)
        self.assertEqual(result[0], comment_id)
        self.assertEqual(result[1], "Alice")
        self.assertEqual(result[2], "Test message")

    def test_get_by_id_nonexistent(self):
        result = self.repo.get_by_id(99999)
        self.assertIsNone(result)

    def test_get_by_id_invalid(self):
        with self.assertRaises(ValueError):
            self.repo.get_by_id(-1)

    def test_get_by_name_existing(self):
        self.repo.add("Alice", "First message")
        self.repo.add("Alice", "Second message")
        self.repo.add("Bob", "Bob's message")
        
        results = self.repo.get_by_name("Alice")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0][1], "Alice")
        self.assertEqual(results[1][1], "Alice")

    def test_get_by_name_nonexistent(self):
        results = self.repo.get_by_name("NonExistent")
        self.assertEqual(len(results), 0)

    def test_get_by_name_empty(self):
        with self.assertRaises(ValueError):
            self.repo.get_by_name("")

    def test_update_existing_comment(self):
        comment_id = self.repo.add("Alice", "Original message")
        result = self.repo.update(comment_id, "Alice Updated", "Updated message")
        self.assertTrue(result)
        
        updated = self.repo.get_by_id(comment_id)
        self.assertEqual(updated[1], "Alice Updated")
        self.assertEqual(updated[2], "Updated message")

    def test_update_nonexistent_comment(self):
        result = self.repo.update(99999, "Name", "Message")
        self.assertFalse(result)

    def test_update_with_invalid_data(self):
        comment_id = self.repo.add("Alice", "Message")
        with self.assertRaises(ValueError):
            self.repo.update(comment_id, "", "New message")

    def test_delete_existing_comment(self):
        comment_id = self.repo.add("Alice", "To be deleted")
        result = self.repo.delete(comment_id)
        self.assertTrue(result)
        
        deleted = self.repo.get_by_id(comment_id)
        self.assertIsNone(deleted)

    def test_delete_nonexistent_comment(self):
        result = self.repo.delete(99999)
        self.assertFalse(result)

    def test_delete_invalid_id(self):
        with self.assertRaises(ValueError):
            self.repo.delete(-1)


if __name__ == '__main__':
    unittest.main()
