#!/usr/bin/env python3
"""
Quick reference example showing how to use insta_audit programmatically
"""

from insta_audit.scraper import InstagramScraper
from insta_audit.analytics import InstagramAnalytics
from insta_audit.recommendations import RecommendationEngine
from insta_audit.formatter import ReportFormatter


def example_complete_audit():
    """Run a complete audit programmatically"""
    
    # Initialize tools
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    recommendations = RecommendationEngine()
    formatter = ReportFormatter()
    
    # Get profile data
    username = 'cristiano'
    profile = scraper.get_profile_data(username)
    print(f"Analyzing @{profile['username']}...")
    
    # Get recent posts
    posts = scraper.get_recent_posts(username, limit=30)
    print(f"Found {len(posts)} posts")
    
    # Calculate metrics
    health = analytics.calculate_health_score(profile, posts)
    print(f"Health Score: {health['score']}/100 ({health['grade']})")
    
    # Get recommendations
    recs = recommendations.generate_recommendations(
        profile, posts, analytics, scraper
    )
    print(f"\nTop 3 Recommendations:")
    for i, rec in enumerate(recs[:3], 1):
        print(f"{i}. {rec['title']} ({rec['priority']})")
    
    # Export
    formatter.generate_html_report(
        profile, health, recs,
        analytics.get_top_posts(posts),
        'audit_example.html'
    )


def example_compare_accounts():
    """Compare multiple accounts"""
    
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    
    usernames = ['cristiano', 'messi', 'neymarjr']
    profiles = []
    posts_list = []
    
    for user in usernames:
        profile = scraper.get_profile_data(user)
        posts = scraper.get_recent_posts(user, limit=20)
        profiles.append(profile)
        posts_list.append(posts)
        print(f"Fetched @{user}: {profile['follower_count']:,} followers")
    
    comparison = analytics.compare_profiles(profiles, posts_list)
    
    print("\nComparison Results:")
    for username, metrics in comparison.items():
        print(f"\n@{username}:")
        print(f"  Engagement Rate: {metrics['engagement_rate']:.2f}%")
        print(f"  Health Score: {metrics['health_score']:.0f}")
        print(f"  Avg Likes: {metrics['avg_likes']:.0f}")


def example_content_analysis():
    """Analyze content performance"""
    
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    
    username = 'yourhandle'
    posts = scraper.get_recent_posts(username, limit=50)
    
    # Get top posts
    top = analytics.get_top_posts(posts, limit=5)
    print("Top 5 Posts:")
    for i, post in enumerate(top, 1):
        print(f"{i}. Shortcode: {post['shortcode']}")
        print(f"   Engagement: {post['engagement']:,}")
    
    # Analyze hashtags
    hashtags = analytics.analyze_hashtag_performance(posts, scraper)
    print("\nTop Hashtags:")
    for tag, stats in list(hashtags.items())[:5]:
        print(f"  {tag}: {stats['avg_engagement']:.0f} avg engagement")


def example_extract_insights():
    """Extract specific insights"""
    
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    
    username = 'yourhandle'
    profile = scraper.get_profile_data(username)
    posts = scraper.get_recent_posts(username, limit=30)
    
    # Caption quality analysis
    caption_quality = analytics.analyze_caption_quality(posts)
    print(f"Caption Quality Score: {caption_quality:.2f}/1.0")
    
    # Engagement rate
    engagement_rate = analytics.calculate_engagement_rate(profile, posts)
    print(f"Engagement Rate: {engagement_rate:.2f}%")
    
    # Posting frequency
    posting_freq = analytics.calculate_posting_frequency(posts)
    print(f"Posting Frequency: {posting_freq:.1f} posts/week")
    
    # Follower to following ratio
    ratio = profile['follower_count'] / max(profile['following_count'], 1)
    print(f"Follower/Following Ratio: {ratio:.1f}x")


if __name__ == '__main__':
    # Uncomment to run examples:
    
    # example_complete_audit()
    # example_compare_accounts()
    # example_content_analysis()
    # example_extract_insights()
    
    print("Edit this file and uncomment examples to run them!")
    print("\nExamples available:")
    print("  - example_complete_audit(): Full audit with recommendations")
    print("  - example_compare_accounts(): Compare multiple profiles")
    print("  - example_content_analysis(): Analyze post performance")
    print("  - example_extract_insights(): Get specific metrics")
