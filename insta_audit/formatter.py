"""
Formatting and output utilities
"""
from typing import Dict, List
from tabulate import tabulate
from colorama import Fore, Style, init
import json

init(autoreset=True)


class ReportFormatter:
    """Formats audit results for display"""
    
    @staticmethod
    def print_health_score(health_score: Dict):
        """Print account health score"""
        score = health_score.get('score', 0)
        grade = health_score.get('grade', 'F')
        
        # Color based on score
        if score >= 80:
            color = Fore.GREEN
        elif score >= 60:
            color = Fore.YELLOW
        else:
            color = Fore.RED
        
        print(f"\n{color}Account Health Score: {score}/100 ({grade}){Style.RESET_ALL}\n")
        
        # Print breakdown
        breakdown = health_score.get('breakdown', {})
        breakdown_data = [
            [k.capitalize(), f"{v:.0f}/{20 if k == 'reach' else (10 if k in ['bio', 'profile'] else 25)}"]
            for k, v in breakdown.items()
        ]
        
        print(tabulate(breakdown_data, headers=['Metric', 'Score'], tablefmt='grid'))
        print()
    
    @staticmethod
    def print_profile_info(profile: Dict):
        """Print profile overview"""
        print(f"\n{Fore.CYAN}Profile Overview{Style.RESET_ALL}")
        print("=" * 50)
        
        profile_data = [
            ['Username', profile.get('username', 'N/A')],
            ['Full Name', profile.get('full_name', 'N/A')],
            ['Followers', f"{profile.get('follower_count', 0):,}"],
            ['Following', f"{profile.get('following_count', 0):,}"],
            ['Posts', profile.get('post_count', 0)],
            ['Verified', 'Yes' if profile.get('is_verified') else 'No'],
            ['Business Account', 'Yes' if profile.get('is_business_account') else 'No'],
        ]
        
        print(tabulate(profile_data, tablefmt='grid'))
        print()
    
    @staticmethod
    def print_recommendations(recommendations: List[Dict]):
        """Print recommendations"""
        if not recommendations:
            print(f"{Fore.YELLOW}No recommendations available{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}Top Recommendations{Style.RESET_ALL}")
        print("=" * 50)
        
        for i, rec in enumerate(recommendations[:5], 1):
            priority_colors = {
                'HIGH': Fore.RED,
                'MEDIUM': Fore.YELLOW,
                'LOW': Fore.GREEN
            }
            
            priority_color = priority_colors.get(rec['priority'], '')
            print(f"\n{i}. {priority_color}{rec['priority']}{Style.RESET_ALL}: {rec['title']}")
            print(f"   Category: {rec['category']}")
            print(f"   Description: {rec['description']}")
            print(f"   Impact: {rec['impact']}")
            print(f"   How: {rec['implementation']}")
    
    @staticmethod
    def print_top_posts(posts: List[Dict]):
        """Print top performing posts"""
        if not posts:
            return
        
        print(f"\n{Fore.CYAN}Top Performing Posts{Style.RESET_ALL}")
        print("=" * 50)
        
        posts_data = []
        for post in posts[:5]:
            engagement = post.get('likes', 0) + post.get('comments', 0)
            caption = post.get('caption', '')[:40] + '...' if len(post.get('caption', '')) > 40 else post.get('caption', '')
            posts_data.append([
                post.get('shortcode', 'N/A'),
                f"{post.get('likes', 0):,}",
                f"{post.get('comments', 0):,}",
                f"{engagement:,}",
                caption
            ])
        
        print(tabulate(posts_data, 
                      headers=['Post', 'Likes', 'Comments', 'Total', 'Caption'],
                      tablefmt='grid'))
        print()
    
    @staticmethod
    def print_hashtag_analysis(hashtag_analysis: Dict):
        """Print hashtag performance"""
        if not hashtag_analysis:
            print(f"{Fore.YELLOW}No hashtag data available{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}Top Performing Hashtags{Style.RESET_ALL}")
        print("=" * 50)
        
        hashtag_data = []
        for tag, stats in list(hashtag_analysis.items())[:10]:
            hashtag_data.append([
                tag,
                stats.get('uses', 0),
                f"{stats.get('avg_likes', 0):.0f}",
                f"{stats.get('avg_comments', 0):.0f}",
                f"{stats.get('avg_engagement', 0):.0f}",
            ])
        
        print(tabulate(hashtag_data,
                      headers=['Hashtag', 'Uses', 'Avg Likes', 'Avg Comments', 'Avg Engagement'],
                      tablefmt='grid'))
        print()
    
    @staticmethod
    def print_comparison(comparison: Dict):
        """Print profile comparison"""
        if not comparison:
            return
        
        print(f"\n{Fore.CYAN}Profile Comparison{Style.RESET_ALL}")
        print("=" * 50)
        
        comparison_data = []
        for username, metrics in comparison.items():
            comparison_data.append([
                username,
                f"{metrics.get('followers', 0):,}",
                f"{metrics.get('engagement_rate', 0):.2f}%",
                f"{metrics.get('health_score', 0):.0f}",
                f"{metrics.get('avg_likes', 0):.0f}",
            ])
        
        print(tabulate(comparison_data,
                      headers=['Profile', 'Followers', 'Engagement %', 'Health Score', 'Avg Likes'],
                      tablefmt='grid'))
        print()
    
    @staticmethod
    def export_json(data: Dict, filename: str) -> str:
        """Export audit data as JSON"""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        return filename
    
    @staticmethod
    def generate_html_report(profile: Dict, health_score: Dict, 
                            recommendations: List[Dict], 
                            top_posts: List[Dict],
                            filename: str = 'audit_report.html') -> str:
        """Generate HTML report"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Instagram Audit Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
                .container {{ max-width: 1000px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; }}
                h1 {{ color: #E1306C; }}
                h2 {{ color: #405DE6; border-bottom: 2px solid #E1306C; padding-bottom: 10px; }}
                .score {{ font-size: 48px; font-weight: bold; color: #E1306C; }}
                .metric {{ display: inline-block; margin: 20px; }}
                .recommendation {{ background: #f9f9f9; padding: 15px; margin: 10px 0; border-left: 4px solid #E1306C; }}
                .high {{ border-left-color: #d32f2f; }}
                .medium {{ border-left-color: #f57c00; }}
                .low {{ border-left-color: #388e3c; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background-color: #E1306C; color: white; }}
                tr:hover {{ background-color: #f5f5f5; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Instagram Audit Report</h1>
                <h2>@{profile.get('username', 'N/A')}</h2>
                
                <h3>Account Health Score</h3>
                <div class="score">{health_score.get('score', 0)}/100</div>
                <p>Grade: <strong>{health_score.get('grade', 'N/A')}</strong></p>
                
                <h3>Profile Metrics</h3>
                <div class="metric">
                    <strong>Followers:</strong> {profile.get('follower_count', 0):,}
                </div>
                <div class="metric">
                    <strong>Engagement Rate:</strong> {health_score.get('engagement_rate', 0):.2f}%
                </div>
                <div class="metric">
                    <strong>Posting Frequency:</strong> {health_score.get('posting_frequency', 0):.1f} posts/week
                </div>
                
                <h2>Top Recommendations</h2>
                {''.join([f'''
                <div class="recommendation {rec['priority'].lower()}">
                    <h4>{rec['title']}</h4>
                    <p><strong>Category:</strong> {rec['category']}</p>
                    <p>{rec['description']}</p>
                    <p><strong>How to implement:</strong> {rec['implementation']}</p>
                </div>
                ''' for rec in recommendations[:5]])}
                
                <h2>Top Performing Posts</h2>
                <table>
                    <tr>
                        <th>Post</th>
                        <th>Likes</th>
                        <th>Comments</th>
                        <th>Total Engagement</th>
                    </tr>
                    {''.join([f'''
                    <tr>
                        <td>{post.get('shortcode', 'N/A')}</td>
                        <td>{post.get('likes', 0):,}</td>
                        <td>{post.get('comments', 0):,}</td>
                        <td>{post.get('likes', 0) + post.get('comments', 0):,}</td>
                    </tr>
                    ''' for post in top_posts[:5]])}
                </table>
            </div>
        </body>
        </html>
        """
        
        with open(filename, 'w') as f:
            f.write(html)
        
        return filename
