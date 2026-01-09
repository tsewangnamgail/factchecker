"""
Text Extraction Service
Handles extraction from news articles and YouTube videos
"""
import requests
from bs4 import BeautifulSoup
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from typing import Optional, Dict
from flask import current_app

from app.models import Document
from app.utils import (
    is_youtube_url, 
    extract_youtube_video_id, 
    extract_domain,
    clean_text,
    format_source_name
)


class TextExtractor:
    """Handles text extraction from various sources."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": current_app.config.get('USER_AGENT', 
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
        })
        self.timeout = current_app.config.get('REQUEST_TIMEOUT', 30)
        self.source_weights = current_app.config.get('SOURCE_WEIGHTS', {})
    
    def extract(self, url: str) -> Optional[Document]:
        """Extract content from a URL (auto-detects type)."""
        try:
            if is_youtube_url(url):
                return self._extract_youtube(url)
            else:
                return self._extract_article(url)
        except Exception as e:
            current_app.logger.error(f"Extraction failed for {url}: {e}")
            return None
    
    def _extract_youtube(self, url: str) -> Optional[Document]:
        """Extract transcript from YouTube video."""
        video_id = extract_youtube_video_id(url)
        if not video_id:
            return None
        
        try:
            # Get transcript
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            
            try:
                transcript = transcript_list.find_transcript(['en', 'en-US', 'en-GB'])
            except:
                transcript = transcript_list.find_generated_transcript(['en'])
            
            transcript_data = transcript.fetch()
            full_text = " ".join([entry['text'] for entry in transcript_data])
            full_text = clean_text(full_text)
            
            # Get metadata
            video_info = self._get_youtube_metadata(video_id)
            channel_name = video_info.get("channel", "YouTube")
            
            return Document(
                content=full_text,
                source_type="youtube",
                source_name=channel_name,
                url=url,
                published_date=video_info.get("published_date"),
                title=video_info.get("title"),
                credibility_weight=self._get_credibility_weight(channel_name.lower())
            )
            
        except (TranscriptsDisabled, NoTranscriptFound) as e:
            current_app.logger.warning(f"No transcript available: {url}")
            return None
        except Exception as e:
            current_app.logger.error(f"YouTube extraction failed: {e}")
            return None
    
    def _get_youtube_metadata(self, video_id: str) -> Dict[str, str]:
        """Get YouTube video metadata via oembed."""
        try:
            oembed_url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
            response = self.session.get(oembed_url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    "title": data.get("title", ""),
                    "channel": data.get("author_name", "YouTube"),
                    "published_date": None
                }
        except:
            pass
        return {"title": "", "channel": "YouTube", "published_date": None}
    
    def _extract_article(self, url: str) -> Optional[Document]:
        """Extract content from news article."""
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Remove unwanted elements
            for element in soup.find_all(['script', 'style', 'nav', 'footer', 
                                          'aside', 'iframe', 'noscript', 'ads']):
                element.decompose()
            
            title = self._extract_title(soup)
            content = self._extract_content(soup)
            pub_date = self._extract_date(soup)
            source_name = self._extract_source_name(url, soup)
            
            if not content or len(content) < 100:
                return None
            
            return Document(
                content=content,
                source_type="news",
                source_name=source_name,
                url=url,
                published_date=pub_date,
                title=title,
                credibility_weight=self._get_credibility_weight(source_name.lower())
            )
            
        except requests.RequestException as e:
            current_app.logger.error(f"Request failed: {e}")
            return None
        except Exception as e:
            current_app.logger.error(f"Article extraction failed: {e}")
            return None
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract article title."""
        selectors = [
            'h1.article-title', 'h1.entry-title', 'h1.post-title',
            'h1[class*="headline"]', 'article h1', '.article-header h1',
            'h1', 'title'
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element and element.get_text(strip=True):
                return element.get_text(strip=True)
        return ""
    
    def _extract_content(self, soup: BeautifulSoup) -> str:
        """Extract main article content."""
        selectors = [
            'article', '[class*="article-body"]', '[class*="article-content"]',
            '[class*="story-body"]', '[class*="post-content"]',
            '[class*="entry-content"]', '.content', 'main'
        ]
        
        for selector in selectors:
            elements = soup.select(selector)
            for element in elements:
                paragraphs = element.find_all(['p', 'h2', 'h3', 'blockquote'])
                if paragraphs:
                    text = " ".join(p.get_text(strip=True) for p in paragraphs)
                    if len(text) > 200:
                        return clean_text(text)
        
        # Fallback
        paragraphs = soup.find_all('p')
        text = " ".join(p.get_text(strip=True) for p in paragraphs)
        return clean_text(text)
    
    def _extract_date(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract publication date."""
        meta_names = [
            'article:published_time', 'datePublished', 'date',
            'pubdate', 'publish-date', 'og:published_time'
        ]
        
        for name in meta_names:
            meta = soup.find('meta', {'property': name}) or soup.find('meta', {'name': name})
            if meta and meta.get('content'):
                return meta['content'][:10]
        
        time_elem = soup.find('time')
        if time_elem and time_elem.get('datetime'):
            return time_elem['datetime'][:10]
        
        return None
    
    def _extract_source_name(self, url: str, soup: BeautifulSoup) -> str:
        """Extract source name."""
        meta = soup.find('meta', {'property': 'og:site_name'})
        if meta and meta.get('content'):
            return meta['content']
        
        domain = extract_domain(url)
        return format_source_name(domain)
    
    def _get_credibility_weight(self, source_name: str) -> float:
        """Get credibility weight for a source."""
        for key, weight in self.source_weights.items():
            if key in source_name:
                return weight
        return self.source_weights.get("default", 0.70)