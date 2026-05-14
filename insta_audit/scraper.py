"""
Instagram data scraper using instagrapi and web scraping
"""
import re
import requests
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
import json
from tqdm import tqdm
import logging
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class InstagramScraper:
    """Scrapes Instagram public data using instagrapi"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
        self.base_url = "https://www.instagram.com"
        
        # Try to initialize instagrapi client
        self.client = None
        try:
            from instagrapi import Client
            username = os.getenv('INSTAGRAM_USERNAME')
            password = os.getenv('INSTAGRAM_PASSWORD')
            
            if username and password:
                self.client = Client()
                self.client.login(username, password)
                logger.info(f"Successfully authenticated with Instagram as {username}")
        except Exception as e:
            logger.warning(f"Could not authenticate with Instagram: {str(e)}. Falling back to web scraping.")
    
    def get_profile_data(self, username: str) -> Optional[Dict]:
        """Scrape profile data from Instagram"""
        try:
            # Try using instagrapi first if authenticated
            if self.client:
                try:
                    user = self.client.user_info_by_username(username)
                    profile_info = {
                        'username': user.username,
                        'full_name': user.full_name,
                        'biography': user.biography,
                        'follower_count': user.follower_count,
                        'following_count': user.following_count,
                        'post_count': user.media_count,
                        'is_verified': getattr(user, 'is_verified', False),
                        'profile_pic_url': user.profile_pic_url,
                        'external_url': getattr(user, 'external_url', ''),
                        'is_business_account': getattr(user, 'is_business_account', False),
                        'has_channel': getattr(user, 'has_channel', False),
                        'bio_links': [],
                    }
                    return profile_info
                except Exception as e:
                    logger.warning(f"instagrapi failed: {str(e)}, trying web scraping")
            
            # Fallback: Try newer Instagram API endpoint
            try:
                url = f"{self.base_url}/api/v1/users/web_profile_info/"
                params = {'username': username}
                response = self.session.get(url, params=params, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    user = data.get('data', {}).get('user', {})
                    profile_info = {
                        'username': user.get('username'),
                        'full_name': user.get('full_name'),
                        'biography': user.get('biography'),
                        'follower_count': user.get('edge_followed_by', {}).get('count', 0),
                        'following_count': user.get('edge_follow', {}).get('count', 0),
                        'post_count': user.get('edge_owner_to_timeline_media', {}).get('count', 0),
                        'is_verified': user.get('is_verified', False),
                        'profile_pic_url': user.get('profile_pic_url_hd'),
                        'external_url': user.get('external_url', ''),
                        'is_business_account': user.get('is_business_account', False),
                        'has_channel': user.get('has_channel', False),
                        'bio_links': user.get('bio_links', []),
                    }
                    return profile_info
            except Exception as e:
                logger.warning(f"API endpoint failed: {str(e)}")
            
            # Final fallback: Get profile page via HTML scraping
            url = f"{self.base_url}/{username}/"
            response = self.session.get(url, timeout=10)
            
            if response.status_code != 200:
                logger.error(f"Profile not found: {username}")
                return None
            
            # Extract JSON data from HTML
            match = re.search(
                r'window\._sharedData\s*=\s*({.*?});',
                response.text,
                re.DOTALL
            )
            
            if not match:
                logger.error(f"Could not extract data for {username}")
                return None
            
            data = json.loads(match.group(1))
            user_data = data.get('entry_data', {}).get('ProfilePage', [{}])[0]
            graphql = user_data.get('graphql', {}).get('user', {})
            
            profile_info = {
                'username': graphql.get('username'),
                'full_name': graphql.get('full_name'),
                'biography': graphql.get('biography'),
                'follower_count': graphql.get('edge_followed_by', {}).get('count', 0),
                'following_count': graphql.get('edge_follow', {}).get('count', 0),
                'post_count': graphql.get('edge_owner_to_timeline_media', {}).get('count', 0),
                'is_verified': graphql.get('is_verified', False),
                'profile_pic_url': graphql.get('profile_pic_url_hd'),
                'external_url': graphql.get('external_url'),
                'is_business_account': graphql.get('is_business_account', False),
                'has_channel': graphql.get('has_channel', False),
                'bio_links': graphql.get('bio_links', []),
            }
            
            return profile_info
        except Exception as e:
            logger.error(f"Error scraping profile {username}: {str(e)}")
            return None
    
    def get_recent_posts(self, username: str, limit: int = 12) -> List[Dict]:
        """Scrape recent posts from profile"""
        try:
            # Try using instagrapi first if authenticated
            if self.client:
                try:
                    user = self.client.user_info_by_username(username)
                    medias = self.client.user_medias(user.pk, amount=limit)
                    
                    posts = []
                    for media in medias:
                        posts.append({
                            'id': media.id,
                            'shortcode': media.code,
                            'caption': media.caption_text or '',
                            'timestamp': media.taken_at.timestamp() if media.taken_at else 0,
                            'likes': media.like_count,
                            'comments': media.comment_count,
                            'type': 'video' if media.media_type == 2 else 'image',
                            'media_type': media.media_type == 2,
                            'image_url': media.thumbnail_url or media.image_versions2.candidates[0].url,
                        })
                    return posts
                except Exception as e:
                    logger.warning(f"instagrapi posts failed: {str(e)}, trying web scraping")
            
            # Fallback: web scraping
            url = f"{self.base_url}/{username}/"
            response = self.session.get(url, timeout=10)
            
            if response.status_code != 200:
                return []
            
            match = re.search(
                r'window\._sharedData\s*=\s*({.*?});',
                response.text,
                re.DOTALL
            )
            
            if not match:
                return []
            
            data = json.loads(match.group(1))
            user_data = data.get('entry_data', {}).get('ProfilePage', [{}])[0]
            edges = user_data.get('graphql', {}).get('user', {}).get('edge_owner_to_timeline_media', {}).get('edges', [])
            
            posts = []
            for edge in edges[:limit]:
                node = edge.get('node', {})
                posts.append({
                    'id': node.get('id'),
                    'shortcode': node.get('shortcode'),
                    'caption': node.get('edge_media_to_caption', {}).get('edges', [{}])[0].get('node', {}).get('text', ''),
                    'timestamp': node.get('taken_at_timestamp'),
                    'likes': node.get('edge_liked_by', {}).get('count', 0),
                    'comments': node.get('edge_media_to_comment', {}).get('count', 0),
                    'type': node.get('__typename'),
                    'media_type': node.get('is_video'),
                    'image_url': node.get('display_url'),
                })
            
            return posts
        except Exception as e:
            logger.error(f"Error scraping posts for {username}: {str(e)}")
            return []
    
    def get_post_details(self, shortcode: str) -> Optional[Dict]:
        """Get detailed engagement data for a specific post"""
        try:
            url = f"{self.base_url}/p/{shortcode}/"
            response = self.session.get(url)
            
            if response.status_code != 200:
                return None
            
            match = re.search(
                r'window\._sharedData\s*=\s*({.*?});',
                response.text,
                re.DOTALL
            )
            
            if not match:
                return None
            
            data = json.loads(match.group(1))
            post_data = data.get('entry_data', {}).get('PostPage', [{}])[0]
            node = post_data.get('graphql', {}).get('shortcode_media', {})
            
            return {
                'id': node.get('id'),
                'shortcode': node.get('shortcode'),
                'likes': node.get('edge_liked_by', {}).get('count', 0),
                'comments': node.get('edge_media_to_comment', {}).get('count', 0),
                'caption': node.get('edge_media_to_caption', {}).get('edges', [{}])[0].get('node', {}).get('text', ''),
                'timestamp': node.get('taken_at_timestamp'),
                'viewers': node.get('video_view_count', 0) if node.get('is_video') else 0,
                'saves': node.get('edge_media_to_saved_by', {}).get('count', 0),
                'shares': node.get('edge_media_to_shares', {}).get('count', 0),
            }
        except Exception as e:
            logger.error(f"Error scraping post {shortcode}: {str(e)}")
            return None
    
    def extract_hashtags(self, text: str) -> List[str]:
        """Extract hashtags from text"""
        return re.findall(r'#\w+', text)
    
    def extract_mentions(self, text: str) -> List[str]:
        """Extract mentions from text"""
        return re.findall(r'@\w+', text)
