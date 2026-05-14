"""
Main CLI interface
"""
import click
import logging
from typing import Optional, List
from insta_audit.scraper import InstagramScraper
from insta_audit.analytics import InstagramAnalytics
from insta_audit.recommendations import RecommendationEngine
from insta_audit.formatter import ReportFormatter
import os
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def normalize_username(username: str) -> str:
    """Remove @ prefix from username if present"""
    return username.lstrip('@')


@click.group()
def cli():
    """Instagram Audit Tool - Comprehensive account analysis and optimization recommendations"""
    pass


@cli.command()
@click.argument('username')
@click.option('--posts', '-p', default=12, help='Number of posts to analyze')
@click.option('--output', '-o', help='Output filename (json, html, or txt)')
@click.option('--format', '-f', type=click.Choice(['json', 'html', 'txt']), default='txt')
def audit(username: str, posts: int, output: Optional[str], format: str):
    """Run complete account audit"""
    username = normalize_username(username)
    click.echo(f"\n🔍 Auditing @{username}...\n")
    
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    recommendation_engine = RecommendationEngine()
    formatter = ReportFormatter()
    
    # Fetch profile data
    click.echo("📊 Fetching profile data...")
    profile = scraper.get_profile_data(username)
    
    if not profile:
        click.echo(f"❌ Could not find profile @{username}")
        return
    
    # Fetch posts
    click.echo(f"📸 Analyzing {posts} recent posts...")
    recent_posts = scraper.get_recent_posts(username, limit=posts)
    
    if not recent_posts:
        click.echo("⚠️  Could not retrieve post data")
        return
    
    # Calculate metrics
    click.echo("📈 Calculating metrics...")
    health_score = analytics.calculate_health_score(profile, recent_posts)
    hashtag_analysis = analytics.analyze_hashtag_performance(recent_posts, scraper)
    top_posts = analytics.get_top_posts(recent_posts, limit=5)
    recommendations = recommendation_engine.generate_recommendations(
        profile, recent_posts, analytics, scraper
    )
    
    # Display results
    formatter.print_profile_info(profile)
    formatter.print_health_score(health_score)
    formatter.print_recommendations(recommendations)
    formatter.print_top_posts(top_posts)
    formatter.print_hashtag_analysis(hashtag_analysis)
    
    # Export if requested
    if output:
        audit_data = {
            'profile': profile,
            'health_score': health_score,
            'recommendations': recommendations,
            'top_posts': top_posts,
            'hashtag_analysis': hashtag_analysis,
            'timestamp': datetime.now().isoformat()
        }
        
        if format == 'json':
            filename = formatter.export_json(audit_data, output)
            click.echo(f"✅ Exported JSON report to {filename}")
        elif format == 'html':
            filename = formatter.generate_html_report(
                profile, health_score, recommendations, top_posts, output
            )
            click.echo(f"✅ Exported HTML report to {filename}")
    
    click.echo("\n✅ Audit complete!\n")


@cli.command()
@click.argument('username')
def health(username: str):
    """Quick health score check"""
    username = normalize_username(username)
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    formatter = ReportFormatter()
    
    click.echo(f"\n📊 Checking health score for @{username}...\n")
    
    profile = scraper.get_profile_data(username)
    if not profile:
        click.echo(f"❌ Could not find profile @{username}")
        return
    
    recent_posts = scraper.get_recent_posts(username, limit=12)
    health_score = analytics.calculate_health_score(profile, recent_posts)
    
    formatter.print_health_score(health_score)


@cli.command()
@click.argument('profiles', nargs=-1, required=True)
def compare(profiles: tuple):
    """Compare multiple profiles"""
    profiles = tuple(normalize_username(p) for p in profiles)
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    formatter = ReportFormatter()
    
    click.echo(f"\n📊 Comparing {len(profiles)} profiles...\n")
    
    profile_data = []
    posts_data = []
    
    for profile_name in profiles:
        profile = scraper.get_profile_data(profile_name)
        if profile:
            profile_data.append(profile)
            posts_data.append(scraper.get_recent_posts(profile_name, limit=12))
        else:
            click.echo(f"⚠️  Could not fetch @{profile_name}")
    
    if profile_data:
        comparison = analytics.compare_profiles(profile_data, posts_data)
        formatter.print_comparison(comparison)
    
    click.echo("\n✅ Comparison complete!\n")


@cli.command()
@click.argument('username')
@click.option('--last', '-l', default=20, help='Analyze last N posts')
@click.option('--suggestions/--no-suggestions', default=True)
def content(username: str, last: int, suggestions: bool):
    """Analyze content performance"""
    username = normalize_username(username)
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    formatter = ReportFormatter()
    
    click.echo(f"\n📸 Analyzing content for @{username}...\n")
    
    profile = scraper.get_profile_data(username)
    if not profile:
        click.echo(f"❌ Could not find profile @{username}")
        return
    
    posts = scraper.get_recent_posts(username, limit=last)
    
    formatter.print_profile_info(profile)
    formatter.print_top_posts(analytics.get_top_posts(posts, limit=5))
    
    if suggestions:
        # Show what to replicate
        top = analytics.get_top_posts(posts, limit=1)
        if top:
            click.echo("\n💡 Success Formula from Top Post:")
            post = top[0]
            click.echo(f"   Caption length: {len(post.get('caption', ''))} characters")
            hashtag_count = len(scraper.extract_hashtags(post.get('caption', '')))
            click.echo(f"   Hashtags: {hashtag_count}")
            mention_count = len(scraper.extract_mentions(post.get('caption', '')))
            click.echo(f"   Mentions: {mention_count}")


@cli.command()
@click.argument('username')
@click.option('--suggestions/--no-suggestions', default=True)
def hashtags(username: str, suggestions: bool):
    """Analyze hashtag strategy"""
    username = normalize_username(username)
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    formatter = ReportFormatter()
    
    click.echo(f"\n#️⃣  Analyzing hashtags for @{username}...\n")
    
    posts = scraper.get_recent_posts(username, limit=30)
    hashtag_analysis = analytics.analyze_hashtag_performance(posts, scraper)
    
    formatter.print_hashtag_analysis(hashtag_analysis)
    
    if suggestions and hashtag_analysis:
        click.echo("\n💡 Hashtag Suggestions:")
        click.echo("\n   High-Performing Hashtags to Focus On:")
        for tag, stats in list(hashtag_analysis.items())[:5]:
            click.echo(f"   • {tag} (avg engagement: {stats.get('avg_engagement', 0):.0f})")
        
        click.echo("\n   Underperforming Hashtags to Replace:")
        bottom_tags = sorted(hashtag_analysis.items(), 
                           key=lambda x: x[1].get('avg_engagement', 0))[:5]
        for tag, stats in bottom_tags:
            click.echo(f"   • {tag} (avg engagement: {stats.get('avg_engagement', 0):.0f})")


@cli.command()
@click.argument('username')
@click.option('--caption', '-c', prompt='Enter your post caption', help='Post caption text')
@click.option('--hashtags', '-t', prompt='Enter hashtags (space-separated)', help='Hashtags for the post')
def preseo(username: str, caption: str, hashtags: str):
    """Check SEO score before posting - optimize your caption & hashtags!"""
    username = normalize_username(username)
    scraper = InstagramScraper()
    analytics = InstagramAnalytics()
    formatter = ReportFormatter()
    
    click.echo(f"\n🔍 Analyzing your post before posting...\n")
    
    # Get profile for context
    profile = scraper.get_profile_data(username)
    if not profile:
        click.echo(f"❌ Could not find profile @{username}")
        return
    
    # Get recent posts to compare against
    recent_posts = scraper.get_recent_posts(username, limit=20)
    
    click.echo(f"📊 SEO Analysis for @{username}\n")
    click.echo("=" * 60)
    
    # Caption Analysis
    click.echo(f"\n📝 CAPTION ANALYSIS:")
    caption_length = len(caption)
    click.echo(f"   Caption Length: {caption_length} characters")
    
    if caption_length < 50:
        click.echo(f"   ⚠️  Too short! Aim for 100-150 chars for better engagement")
    elif caption_length > 2200:
        click.echo(f"   ⚠️  Too long! Instagram cuts captions over 2200 chars")
    else:
        click.echo(f"   ✅ Good length!")
    
    # Hashtag Analysis
    hashtag_list = hashtags.split()
    click.echo(f"\n#️⃣  HASHTAG ANALYSIS:")
    click.echo(f"   Hashtag Count: {len(hashtag_list)}")
    
    if len(hashtag_list) < 5:
        click.echo(f"   ⚠️  Too few! Use at least 10-15 hashtags")
    elif len(hashtag_list) > 30:
        click.echo(f"   ⚠️  Too many! Max 30 hashtags. Instagram may flag this")
    else:
        click.echo(f"   ✅ Good count!")
    
    # Get top hashtags from user's history
    if recent_posts:
        top_performing = analytics.analyze_hashtag_performance(recent_posts, scraper)
        click.echo(f"\n   Your Top Performing Hashtags:")
        for tag, stats in list(top_performing.items())[:5]:
            if tag.lstrip('#') in hashtags:
                click.echo(f"   ✅ {tag} (using this is good!)")
            else:
                click.echo(f"   💡 {tag} (consider adding this)")
    
    # Mentions & Links
    mentions = scraper.extract_mentions(caption)
    links_count = caption.count('http')
    
    click.echo(f"\n🔗 OTHER ELEMENTS:")
    click.echo(f"   Mentions: {len(mentions)}")
    click.echo(f"   Links: {links_count}")
    
    if len(mentions) == 0:
        click.echo(f"   💡 Consider mentioning collaborators or brands")
    
    # Call-to-action check
    cta_words = ['comment', 'tag', 'share', 'follow', 'save', 'dm', 'link in bio']
    has_cta = any(word in caption.lower() for word in cta_words)
    click.echo(f"\n📢 CALL-TO-ACTION:")
    if has_cta:
        click.echo(f"   ✅ You have a CTA (Good for engagement!)")
    else:
        click.echo(f"   ⚠️  No CTA found. Add one: 'Save this!', 'Tag a friend', etc.")
    
    # Generate SEO Score
    score = 0
    if 50 <= caption_length <= 2200:
        score += 25
    if 10 <= len(hashtag_list) <= 30:
        score += 25
    if has_cta:
        score += 25
    if len(mentions) > 0:
        score += 15
    if links_count > 0:
        score += 10
    
    score = min(score, 100)
    
    click.echo(f"\n" + "=" * 60)
    click.echo(f"📈 OVERALL SEO SCORE: {score}/100")
    
    if score >= 80:
        click.echo(f"🎉 Excellent! Your post is optimized!")
    elif score >= 60:
        click.echo(f"👍 Good! Make a few tweaks above")
    else:
        click.echo(f"📝 Needs improvement. Follow suggestions above")
    
    click.echo("\n✨ Ready to post? Apply these suggestions first!\n")


@cli.command()
def version():
    """Show version"""
    from insta_audit import __version__
    click.echo(f"Instagram Audit Tool v{__version__}")


if __name__ == '__main__':
    cli()
