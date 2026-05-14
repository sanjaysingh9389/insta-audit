"""
Analytics engine for Instagram data
"""
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import statistics
from collections import Counter
import logging

logger = logging.getLogger(__name__)


class InstagramAnalytics:
    """Analyzes Instagram metrics and provides insights"""
    
    def __init__(self):
        pass
    
    def calculate_health_score(self, profile: Dict, posts: List[Dict]) -> Dict:
        """Calculate overall account health score (0-100)"""
        if not profile or not posts:
            return {'score': 0, 'breakdown': {}, 'grade': 'F'}
        
        scores = {}
        
        # Follower growth potential (0-20 points)
        follower_count = profile.get('follower_count', 0)
        if follower_count > 100000:
            scores['reach'] = 20
        elif follower_count > 50000:
            scores['reach'] = 18
        elif follower_count > 10000:
            scores['reach'] = 15
        elif follower_count > 1000:
            scores['reach'] = 10
        else:
            scores['reach'] = 5
        
        # Engagement rate (0-25 points)
        engagement_rate = self.calculate_engagement_rate(profile, posts)
        if engagement_rate > 10:
            scores['engagement'] = 25
        elif engagement_rate > 7:
            scores['engagement'] = 20
        elif engagement_rate > 5:
            scores['engagement'] = 15
        elif engagement_rate > 3:
            scores['engagement'] = 10
        else:
            scores['engagement'] = 5
        
        # Content consistency (0-20 points)
        posting_frequency = self.calculate_posting_frequency(posts)
        if posting_frequency > 7:  # posts per week
            scores['consistency'] = 20
        elif posting_frequency > 4:
            scores['consistency'] = 15
        elif posting_frequency > 2:
            scores['consistency'] = 10
        else:
            scores['consistency'] = 5
        
        # Bio optimization (0-10 points)
        bio = profile.get('biography', '')
        external_url = profile.get('external_url', '')
        scores['bio'] = 0
        if bio and len(bio) > 20:
            scores['bio'] += 5
        if external_url:
            scores['bio'] += 5
        
        # Verification & profile completeness (0-10 points)
        scores['profile'] = 0
        if profile.get('is_verified'):
            scores['profile'] += 5
        if profile.get('is_business_account'):
            scores['profile'] += 3
        if profile.get('profile_pic_url'):
            scores['profile'] += 2
        
        # Caption quality (0-15 points)
        caption_quality = self.analyze_caption_quality(posts)
        scores['content_quality'] = caption_quality * 15
        
        total_score = sum(scores.values())
        grade = self._score_to_grade(total_score)
        
        return {
            'score': min(100, total_score),
            'grade': grade,
            'breakdown': scores,
            'engagement_rate': engagement_rate,
            'follower_count': follower_count,
            'posting_frequency': posting_frequency,
        }
    
    def calculate_engagement_rate(self, profile: Dict, posts: List[Dict]) -> float:
        """Calculate average engagement rate"""
        if not posts or profile.get('follower_count', 0) == 0:
            return 0
        
        total_engagement = 0
        for post in posts:
            likes = post.get('likes', 0)
            comments = post.get('comments', 0)
            total_engagement += (likes + comments)
        
        avg_engagement = total_engagement / len(posts) if posts else 0
        engagement_rate = (avg_engagement / profile.get('follower_count', 1)) * 100
        
        return round(engagement_rate, 2)
    
    def calculate_posting_frequency(self, posts: List[Dict]) -> float:
        """Calculate average posts per week"""
        if len(posts) < 2:
            return 0
        
        timestamps = sorted([p.get('timestamp', 0) for p in posts if p.get('timestamp')])
        if len(timestamps) < 2:
            return 0
        
        oldest_post = datetime.fromtimestamp(timestamps[0])
        newest_post = datetime.fromtimestamp(timestamps[-1])
        days_diff = (newest_post - oldest_post).days + 1
        
        if days_diff == 0:
            return 0
        
        weeks = days_diff / 7
        posts_per_week = len(posts) / weeks
        
        return round(posts_per_week, 2)
    
    def analyze_caption_quality(self, posts: List[Dict]) -> float:
        """Analyze caption quality (0-1 score)"""
        if not posts:
            return 0
        
        quality_scores = []
        
        for post in posts:
            caption = post.get('caption', '')
            score = 0
            
            # Length (good captions are typically 50-300 chars)
            if 50 <= len(caption) <= 300:
                score += 0.3
            elif len(caption) > 300:
                score += 0.2
            
            # Has hashtags
            if '#' in caption:
                hashtag_count = caption.count('#')
                if 3 <= hashtag_count <= 30:
                    score += 0.3
                elif hashtag_count < 3:
                    score += 0.1
            
            # Has call to action
            ctas = ['comment', 'tag', 'share', 'follow', 'click', 'link', 'dm', 'message']
            if any(cta in caption.lower() for cta in ctas):
                score += 0.2
            
            # Has emojis (emotional engagement)
            emoji_count = len([c for c in caption if ord(c) > 127])
            if emoji_count > 0:
                score += 0.2
            
            quality_scores.append(min(score, 1.0))
        
        return sum(quality_scores) / len(quality_scores) if quality_scores else 0
    
    def analyze_hashtag_performance(self, posts: List[Dict], scraper) -> Dict:
        """Analyze hashtag performance"""
        hashtag_stats = {}
        
        for post in posts:
            caption = post.get('caption', '')
            hashtags = scraper.extract_hashtags(caption)
            
            for hashtag in hashtags:
                if hashtag not in hashtag_stats:
                    hashtag_stats[hashtag] = {
                        'uses': 0,
                        'total_likes': 0,
                        'total_comments': 0,
                        'appearances': 0
                    }
                
                hashtag_stats[hashtag]['uses'] += 1
                hashtag_stats[hashtag]['total_likes'] += post.get('likes', 0)
                hashtag_stats[hashtag]['total_comments'] += post.get('comments', 0)
                hashtag_stats[hashtag]['appearances'] += 1
        
        # Calculate average engagement per hashtag
        for tag, stats in hashtag_stats.items():
            if stats['appearances'] > 0:
                stats['avg_likes'] = stats['total_likes'] / stats['appearances']
                stats['avg_comments'] = stats['total_comments'] / stats['appearances']
                stats['avg_engagement'] = (stats['avg_likes'] + stats['avg_comments']) / 2
        
        # Sort by engagement
        sorted_tags = sorted(hashtag_stats.items(), 
                           key=lambda x: x[1].get('avg_engagement', 0), 
                           reverse=True)
        
        return dict(sorted_tags[:20])  # Top 20 hashtags
    
    def get_top_posts(self, posts: List[Dict], limit: int = 5) -> List[Dict]:
        """Get top performing posts by engagement"""
        posts_with_engagement = []
        
        for post in posts:
            engagement = post.get('likes', 0) + post.get('comments', 0)
            posts_with_engagement.append({**post, 'engagement': engagement})
        
        sorted_posts = sorted(posts_with_engagement, key=lambda x: x['engagement'], reverse=True)
        return sorted_posts[:limit]
    
    def get_worst_posts(self, posts: List[Dict], limit: int = 5) -> List[Dict]:
        """Get underperforming posts"""
        posts_with_engagement = []
        
        for post in posts:
            engagement = post.get('likes', 0) + post.get('comments', 0)
            posts_with_engagement.append({**post, 'engagement': engagement})
        
        sorted_posts = sorted(posts_with_engagement, key=lambda x: x['engagement'])
        return sorted_posts[:limit]
    
    def compare_profiles(self, profiles: List[Dict], posts_list: List[List[Dict]]) -> Dict:
        """Compare multiple profiles"""
        comparison = {}
        
        for profile, posts in zip(profiles, posts_list):
            username = profile.get('username', 'Unknown')
            comparison[username] = {
                'followers': profile.get('follower_count', 0),
                'following': profile.get('following_count', 0),
                'posts': profile.get('post_count', 0),
                'engagement_rate': self.calculate_engagement_rate(profile, posts),
                'posting_frequency': self.calculate_posting_frequency(posts),
                'health_score': self.calculate_health_score(profile, posts)['score'],
                'avg_likes': sum(p.get('likes', 0) for p in posts) / len(posts) if posts else 0,
                'avg_comments': sum(p.get('comments', 0) for p in posts) / len(posts) if posts else 0,
            }
        
        return comparison
    
    @staticmethod
    def _score_to_grade(score: float) -> str:
        """Convert score to letter grade"""
        if score >= 90:
            return 'A'
        elif score >= 80:
            return 'B'
        elif score >= 70:
            return 'C'
        elif score >= 60:
            return 'D'
        else:
            return 'F'
