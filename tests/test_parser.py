import unittest
from unittest.mock import Mock, patch, MagicMock
import tempfile
import os
from src.parser import ForumParser
from src.database import DatabaseRepository


SAMPLE_HTML_VALID = """
<!DOCTYPE html>
<html>
<head><title>Test Forum</title></head>
<body>
    <div class="comment">
        <span class="author">Alice</span>
        <div class="message">Great article! Thanks for sharing.</div>
    </div>
    <div class="comment">
        <span class="author">Bob</span>
        <div class="message">I completely agree with this perspective.</div>
    </div>
    <div class="comment">
        <span class="author">Charlie</span>
        <div class="message">Very informative post.</div>
    </div>
</body>
</html>
"""

SAMPLE_HTML_EMPTY = """
<!DOCTYPE html>
<html>
<head><title>Empty Forum</title></head>
<body>
    <div class="container">
        <p>No comments yet.</p>
    </div>
</body>
</html>
"""

SAMPLE_HTML_MALFORMED = """
<!DOCTYPE html>
<html>
<body>
    <div class="comment">
        <span class="author">OnlyAuthor</span>
    </div>
    <div class="comment">
        <div class="message">OnlyMessage without author</div>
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
        self.assertEqual(result[0]['name'], 'Alice')
        self.assertEqual(result[0]['message'], 'Great article! Thanks for sharing.')
        self.assertEqual(result[1]['name'], 'Bob')
        self.assertEqual(result[2]['name'], 'Charlie')

    def test_parse_html_empty(self):
        result = self.parser.parse_html(SAMPLE_HTML_EMPTY)
        self.assertEqual(len(result), 0)

    def test_parse_html_malformed(self):
        result = self.parser.parse_html(SAMPLE_HTML_MALFORMED)
        self.assertEqual(len(result), 0)

    def test_parse_html_whitespace_cleanup(self):
        html_with_whitespace = """
        <div class="comment">
            <span class="author">  Spaced Name  </span>
            <div class="message">  Spaced Message  </div>
        </div>
        """
        result = self.parser.parse_html(html_with_whitespace)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['name'], 'Spaced Name')
        self.assertEqual(result[0]['message'], 'Spaced Message')

    @patch('src.parser.requests.get')
    def test_parse_page_success(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = SAMPLE_HTML_VALID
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

    @patch('src.parser.requests.get')
    def test_parse_page_network_error(self, mock_get):
        mock_get.side_effect = Exception("Network error")

        with self.assertRaises(Exception):
            self.parser.parse_page("https://example.com/forum")

    def test_save_to_db_valid_data(self):
        parsed_data = [
            {'name': 'Alice', 'message': 'First comment'},
            {'name': 'Bob', 'message': 'Second comment'}
        ]
        
        result = self.parser.save_to_db(parsed_data, self.repo)
        self.assertEqual(result, 2)
        
        alice_comments = self.repo.get_by_name('Alice')
        self.assertEqual(len(alice_comments), 1)
        self.assertEqual(alice_comments[0][2], 'First comment')

    def test_save_to_db_empty_data(self):
        result = self.parser.save_to_db([], self.repo)
        self.assertEqual(result, 0)

    def test_save_to_db_invalid_data(self):
        invalid_data = [
            {'name': '', 'message': 'No name'},
            {'name': 'Valid', 'message': ''}
        ]
        
        result = self.parser.save_to_db(invalid_data, self.repo)
        self.assertEqual(result, 0)

    def test_save_to_db_partial_success(self):
        mixed_data = [
            {'name': 'Valid', 'message': 'Good comment'},
            {'name': '', 'message': 'Invalid - no name'},
            {'name': 'Another Valid', 'message': 'Another good comment'}
        ]
        
        result = self.parser.save_to_db(mixed_data, self.repo)
        self.assertEqual(result, 2)

    @patch('src.parser.requests.get')
    def test_full_workflow_parse_and_save(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = SAMPLE_HTML_VALID
        mock_response.content = SAMPLE_HTML_VALID.encode('utf-8')
        mock_get.return_value = mock_response

        parsed_data = self.parser.parse_page("https://example.com/forum")
        saved_count = self.parser.save_to_db(parsed_data, self.repo)
        
        self.assertEqual(saved_count, 3)
        
        alice = self.repo.get_by_name('Alice')
        self.assertEqual(len(alice), 1)
        self.assertEqual(alice[0][2], 'Great article! Thanks for sharing.')


if __name__ == '__main__':
    unittest.main()
