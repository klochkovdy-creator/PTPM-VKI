import requests
from bs4 import BeautifulSoup
from typing import List, Dict


class ForumParser:
    """Парсер для извлечения комментариев с форумов."""
    
    def __init__(self):
        """Инициализация парсера с заголовками для запросов."""
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    
    def parse_page(self, url: str) -> List[Dict]:
        """
        Парсинг страницы форума для извлечения комментариев.
        
        Args:
            url: URL страницы форума
            
        Returns:
            Список словарей с полями: id, name, message
            
        Raises:
            requests.RequestException: при ошибке сети
        """
        response = requests.get(url, headers=self.headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        return self._extract_comments(soup)
    
    def parse_html(self, html_content: str) -> List[Dict]:
        """
        Парсинг HTML-контента (для тестов с фикстурами).
        
        Args:
            html_content: HTML-код страницы
            
        Returns:
            Список словарей с полями: id, name, message
        """
        soup = BeautifulSoup(html_content, 'html.parser')
        return self._extract_comments(soup)
    
    def _extract_comments(self, soup: BeautifulSoup) -> List[Dict]:
        """
        Извлечение комментариев из BeautifulSoup объекта.
        
        Args:
            soup: объект BeautifulSoup
            
        Returns:
            Список словарей с данными комментариев
        """
        comments = []
        
        comment_divs = soup.find_all('div', class_='comment')
        
        for div in comment_divs:
            name_elem = div.find('span', class_='author')
            message_elem = div.find('div', class_='message')
            
            if name_elem and message_elem:
                name = name_elem.get_text(strip=True)
                message = message_elem.get_text(strip=True)
                
                if name and message:
                    comments.append({
                        'name': name,
                        'message': message
                    })
        
        return comments
    
    def save_to_db(self, parsed_data: List[Dict], repository) -> int:
        """
        Сохранение спарсенных данных в БД.
        
        Args:
            parsed_data: список словарей с комментариями
            repository: объект DatabaseRepository
            
        Returns:
            Количество успешно сохранённых записей
        """
        saved_count = 0
        
        for comment in parsed_data:
            try:
                repository.add(
                    username=comment['name'],
                    message=comment['message']
                )
                saved_count += 1
            except Exception:
                continue
        
        return saved_count
