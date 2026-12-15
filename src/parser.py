import requests
from bs4 import BeautifulSoup
from typing import List, Dict


class ForumParser:
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    
    def parse_page(self, url: str) -> List[Dict]:
        response = requests.get(url, headers=self.headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        return self._extract_comments(soup)
    
    def parse_html(self, html_content: str) -> List[Dict]:
        soup = BeautifulSoup(html_content, 'html.parser')
        return self._extract_comments(soup)
    
    def _extract_comments(self, soup: BeautifulSoup) -> List[Dict]:
        comments = []
        
        comment_divs = soup.find_all('div', class_='comment')
        
        for div in comment_divs:
            comment_id = div.get('data-id') or div.get('id', '').replace('comment-', '')
            
            if not comment_id:
                continue
            
            try:
                comment_id = int(comment_id)
            except ValueError:
                continue
            
            name_elem = div.find('span', class_='author') or div.find('span', class_='username')
            message_elem = div.find('div', class_='message') or div.find('p', class_='text')
            
            if name_elem and message_elem:
                name = name_elem.get_text(strip=True)
                message = str(message_elem)
                
                comments.append({
                    'id': comment_id,
                    'name': name,
                    'message': message
                })
        
        return comments
    
    def save_to_db(self, parsed_data: List[Dict], repository) -> int:
        saved_count = 0
        
        for comment in parsed_data:
            try:
                repository.add(
                    comment_id=comment['id'],
                    username=comment['name'],
                    message=comment['message']
                )
                saved_count += 1
            except Exception:
                continue
        
        return saved_count
