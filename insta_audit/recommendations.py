"""
Recommendations engine for actionable insights
"""
from typing import Dict, List, Tuple
import logging

logger = logging.getLogger(__name__)


class RecommendationEngine:
    """Generates actionable recommendations based on analysis"""
    
    def __init__(self):
        pass
    
    def generate_recommendations(self, 
                               profile: Dict, 
                               posts: List[Dict],
                               analytics,
                               scraper) -> List[Dict]:
        """Generate prioritized recommendations"""
        recommendations = []
        
        # 1. Content Frequency
        posting_freq = analytics.calculate_posting_frequency(posts)
        if posting_freq < 2:
            recommendations.append({
                'category': 'Posting Strategy',
                'priority': 'HIGH',
                'title': 'Increase posting frequency',
                'description': f'You\'re posting {posting_freq:.1f} times per week. Aim for 3-5 posts per week to boost visibility.',
                'impact': 'High visibility increase',
                'implementation': 'Plan content calendar, batch create content, use scheduling tools'
            })
        
        # 2. Engagement Rate
        eng_rate = analytics.calculate_engagement_rate(profile, posts)
        if eng_rate < 3:
            recommendations.append({
                'category': 'Engagement',
                'priority': 'HIGH',
                'title': 'Improve engagement rate',
                'description': f'Your engagement rate is {eng_rate:.2f}%. Industry standard is 3-6%. Add CTAs and respond to comments.',
                'impact': 'Stronger community connection',
                'implementation': 'Add 1-2 CTAs per post, respond to 100% of comments, ask questions in captions'
            })
        
        # 3. Caption Optimization
        caption_quality = analytics.analyze_caption_quality(posts)
        if caption_quality < 0.6:
            recommendations.append({
                'category': 'Content Quality',
                'priority': 'HIGH',
                'title': 'Optimize captions for engagement',
                'description': 'Your captions need improvement. Aim for 50-300 characters with 5-30 hashtags, CTAs, and emojis.',
                'impact': 'Higher click-through and interaction rates',
                'implementation': 'Use storytelling, add 1-2 emojis, include clear CTA, place hashtags strategically'
            })
        
        # 4. Hashtag Strategy
        hashtag_analysis = analytics.analyze_hashtag_performance(posts, scraper)
        weak_hashtags = [tag for tag, stats in hashtag_analysis.items() 
                        if stats.get('avg_engagement', 0) < 10]
        
        if len(weak_hashtags) > len(hashtag_analysis) / 2:
            recommendations.append({
                'category': 'Hashtag Strategy',
                'priority': 'MEDIUM',
                'title': 'Refine hashtag selection',
                'description': f'Many of your hashtags ({len(weak_hashtags)}) have low engagement. Mix popular and niche tags.',
                'impact': 'Better content discoverability',
                'implementation': 'Use 5-10 high-volume tags, 10-15 mid-volume, 5-10 micro-niche tags per post'
            })
        
        # 5. Content Mix
        video_posts = [p for p in posts if p.get('media_type')]
        video_ratio = len(video_posts) / len(posts) if posts else 0
        
        if video_ratio < 0.2:
            recommendations.append({
                'category': 'Content Diversification',
                'priority': 'MEDIUM',
                'title': 'Add more video content',
                'description': f'Only {video_ratio*100:.0f}% of your posts are videos. Reels get 50% more engagement.',
                'impact': 'Increased reach and shares',
                'implementation': 'Publish 1-2 Reels per week, use trending audio, keep under 60 seconds'
            })
        
        # 6. Bio Optimization
        bio = profile.get('biography', '')
        external_url = profile.get('external_url', '')
        
        if len(bio) < 50:
            recommendations.append({
                'category': 'Profile Optimization',
                'priority': 'MEDIUM',
                'title': 'Enhance your bio',
                'description': 'Your bio is short and lacks keywords. Make it compelling and keyword-rich.',
                'impact': 'Improved profile discoverability',
                'implementation': 'Include: profession/niche, 1-2 emojis, clear value proposition, CTA'
            })
        
        if not external_url:
            recommendations.append({
                'category': 'Profile Optimization',
                'priority': 'MEDIUM',
                'title': 'Add link in bio',
                'description': 'Use Instagram\'s bio link feature to direct followers to your website or landing page.',
                'impact': 'Drive traffic and conversions',
                'implementation': 'Use bio link tools (Linktree, Later) or Instagram\'s built-in link feature'
            })
        
        # 7. Post Timing
        timing_analysis = self._analyze_posting_times(posts)
        recommendations.append({
            'category': 'Posting Strategy',
            'priority': 'LOW',
            'title': 'Optimize posting times',
            'description': f'Post when your audience is most active. Best times for your niche: {timing_analysis}',
            'impact': 'Higher immediate reach',
                'implementation': 'Use Instagram Insights to find peak hours, schedule posts using Meta Business Suite'
        })
        
        # 8. Competitor Gap Analysis
        recommendations.append({
            'category': 'Competitive Analysis',
            'priority': 'LOW',
            'title': 'Monitor competitor strategies',
            'description': 'Analyze top competitors in your niche for emerging trends and strategies.',
            'impact': 'Stay ahead of market trends',
            'implementation': 'Run monthly competitor audit, track their top posts, analyze their hashtag strategy'
        })
        
        # Sort by priority
        priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
        recommendations.sort(key=lambda x: priority_order.get(x['priority'], 3))
        
        return recommendations
    
    def _analyze_posting_times(self, posts: List[Dict]) -> str:
        """Analyze best posting times"""
        from datetime import datetime
        
        hours = []
        for post in posts:
            if post.get('timestamp'):
                dt = datetime.fromtimestamp(post['timestamp'])
                hours.append(dt.hour)
        
        if not hours:
            return "No data available"
        
        # Find peak hours
        from collections import Counter
        hour_counts = Counter(hours)
        peak_hours = hour_counts.most_common(3)
        
        peak_hour_list = [f"{h[0]}:00" for h in peak_hours]
        return ", ".join(peak_hour_list)
    
    def get_quick_wins(self, recommendations: List[Dict]) -> List[Dict]:
        """Filter quick win recommendations that are easy to implement"""
        quick_wins = [
            r for r in recommendations 
            if r['priority'] in ['HIGH', 'MEDIUM'] 
            and r['category'] in ['Profile Optimization', 'Content Quality']
        ]
        return quick_wins[:3]
    
    def estimate_impact(self, recommendation: Dict) -> Dict:
        """Estimate potential impact of implementing recommendation"""
        impacts = {
            'Posting Strategy': {'reach': 'High', 'engagement': 'Medium', 'followers': 'High'},
            'Engagement': {'reach': 'Medium', 'engagement': 'High', 'followers': 'High'},
            'Content Quality': {'reach': 'High', 'engagement': 'High', 'followers': 'Medium'},
            'Hashtag Strategy': {'reach': 'High', 'engagement': 'Medium', 'followers': 'High'},
            'Content Diversification': {'reach': 'High', 'engagement': 'High', 'followers': 'Medium'},
            'Profile Optimization': {'reach': 'Medium', 'engagement': 'Low', 'followers': 'Medium'},
        }
        
        return impacts.get(recommendation['category'], {
            'reach': 'Low', 'engagement': 'Low', 'followers': 'Low'
        })
