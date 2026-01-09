"""
Utility Helper Functions
"""
import re
from urllib.parse import urlparse
from typing import Optional
import validators


def is_valid_url(url: str) -> bool:
    """Validate URL format."""
    if not url:
        return False
    return validators.url(url) is True


def is_youtube_url(url: str) -> bool:
    """Check if URL is a YouTube video."""
    youtube_patterns = [
        r'youtube\.com/watch',
        r'youtu\.be/',
        r'youtube\.com/embed/',
        r'youtube\.com/v/',
        r'youtube\.com/shorts/'
    ]
    return any(re.search(pattern, url.lower()) for pattern in youtube_patterns)


def extract_youtube_video_id(url: str) -> Optional[str]:
    """Extract video ID from YouTube URL."""
    patterns = [
        r'(?:v=|/)([0-9A-Za-z_-]{11})(?:[&?]|$)',
        r'youtu\.be/([0-9A-Za-z_-]{11})',
        r'embed/([0-9A-Za-z_-]{11})',
        r'shorts/([0-9A-Za-z_-]{11})',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def extract_domain(url: str) -> str:
    """Extract domain name from URL."""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    domain = re.sub(r'^www\.', '', domain)
    return domain


def clean_text(text: str) -> str:
    """Clean and normalize text content."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    # Remove special characters but keep punctuation
    text = re.sub(r'[^\w\s.,!?;:\'"()\-–—]', '', text)
    return text.strip()


def truncate_text(text: str, max_length: int = 200) -> str:
    """Truncate text to specified length."""
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def format_source_name(domain: str) -> str:
    """Format domain to readable source name."""
    name = domain.split('.')[0]
    return name.replace('-', ' ').title()