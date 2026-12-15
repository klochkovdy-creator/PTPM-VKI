import unittest
from unittest.mock import Mock, patch
import tempfile
import os
from src.parser import ForumParser
from src.database import DatabaseRepository


SAMPLE_HTML_VALID = """
<!DOCTYPE html>
<html>
<body>
    <div class="comment" data-id="1">
        <span class="author">Alice</span>
        <div class="message">Great article! Thanks for sharing.</div>
    </div>
    <div class="comment" data-id="2">
        <span class="author">Bob</span>
        <div class="message">I completely agree with this perspective.</div>
    </div>
    <div class="comment" data-id="3">
        <span class="author">Charlie</span>
        <div class="message">Very informative post.</div>
    </div>
</body>
</html>
"""

SAMPLE_HTML_EMPTY = """
<!DOCTYPE html>
<html>
<body>
    <div class="container">
        <p>No comments yet.</p>
    </div>
</body>
</html>
"""


class TestForumParser(unittest.TestCase):
    
    def setUp(self):
        self.parser = ForumParser()
        self.temp_fd, self.temp_path = tempfile.mkstemp(suffix='.db')
        os.close(self.temp_fd)
        self.repo = DatabaseRepository(self.temp_path)

    def tearDown(self):
        self.repo.close()
        if os.path.exists(self.temp_path):
            os.remove(self.temp_path)

    def test_parse_html_valid(self):
        result = self.parser.parse_html(SAMPLE_HTML_VALID)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]['id'], 1)
        self.assertEqual(result[0]['name'], 'Alice')
        self.assertIn('Great article', result[0]['message'])

    def test_parse_html_empty(self):
        result = self.parser.parse_html(SAMPLE_HTML_EMPTY)
        self.assertEqual(len(result), 0)

    @patch('src.parser.requests.get')
    def test_parse_page_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = SAMPLE_HTML_VALID.encode('utf-8')
        mock_get.return_value = mock_response

        result = self.parser.parse_page("https://example.com/forum")
        
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]['name'], 'Alice')
        mock_get.assert_called_once_with("https://example.com/forum", headers=self.parser.headers, timeout=10)

    @patch('src.parser.requests.get')
    def test_parse_page_http_error(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = Exception("404 Not Found")
        mock_get.return_value = mock_response

        with self.assertRaises(Exception):
            self.parser.parse_page("https://example.com/nonexistent")

    def test_save_to_db_valid_data(self):
        parsed_data = [
            {'id': 1, 'name': 'Alice', 'message': 'First comment'},
            {'id': 2, 'name': 'Bob', 'message': 'Second comment'}
        ]
        
        result = self.parser.save_to_db(parsed_data, self.repo)
        self.assertEqual(result, 2)
        
        alice_comment = self.repo.get_by_id(1)
        self.assertIsNotNone(alice_comment)
        self.assertEqual(alice_comment['name'], 'Alice')

    def test_save_to_db_empty_data(self):
        result = self.parser.save_to_db([], self.repo)
        self.assertEqual(result, 0)


if __name__ == '__main__':
    unittest.main()
