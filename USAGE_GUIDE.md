# Advanced Usage Guide

## Full Account Audit

Get a comprehensive analysis of an Instagram account:

```bash
python -m insta_audit audit @your_handle --posts 30 --output report.html --format html
```

**Output includes:**
- Account health score (0-100)
- Engagement rate analysis
- Content performance breakdown
- Top and underperforming posts
- Hashtag effectiveness
- Detailed recommendations

## Quick Health Check

```bash
python -m insta_audit health @username
```

Returns just the health score breakdown without detailed analysis.

## Competitor Benchmarking

```bash
python -m insta_audit compare @you @competitor1 @competitor2 @competitor3
```

**Comparison metrics:**
- Follower count
- Engagement rate
- Health score
- Average likes and comments
- Posting frequency

## Content Analysis

Analyze your content strategy in detail:

```bash
python -m insta_audit content @username --last 50 --suggestions
```

**Shows:**
- Your top 5 performing posts
- Success formula from best posts
- Caption characteristics
- Hashtag usage patterns

## Hashtag Strategy Analysis

```bash
python -m insta_audit hashtags @username --suggestions
```

**Recommendations include:**
- Top-performing hashtags to keep using
- Underperforming hashtags to replace
- Hashtag performance metrics
- Usage frequency

## Export Formats

### HTML Report (Best for sharing)
```bash
python -m insta_audit audit @username --output report.html --format html
```
Creates a professional HTML report with styled tables and recommendations.

### JSON Report (Best for data)
```bash
python -m insta_audit audit @username --output report.json --format json
```
Full raw data in JSON format for programmatic use.

### Text Report (CLI output)
```bash
python -m insta_audit audit @username --format txt
```
Formatted text output in terminal.

## Advanced Workflows

### Monthly Competitor Tracking
```bash
#!/bin/bash
# Save this as track_competitors.sh

COMPETITORS=("@competitor1" "@competitor2" "@competitor3")
DATE=$(date +%Y-%m-%d)

for comp in "${COMPETITORS[@]}"; do
    echo "Tracking $comp..."
    python -m insta_audit audit $comp --posts 20 \
        --output "reports/${comp}_${DATE}.json" --format json
done

echo "✅ Tracking complete"
```

### Content Optimization Workflow
```bash
# 1. Analyze current state
python -m insta_audit content @you --last 30

# 2. Get recommendations
python -m insta_audit audit @you --posts 30

# 3. Implement top 3 recommendations
# 4. Re-run audit after 2 weeks to measure improvement
```

### Build a Report Dashboard
Use the JSON output to build your own dashboard:

```python
import json
from insta_audit.formatter import ReportFormatter

# Load audit data
with open('report.json', 'r') as f:
    data = json.load(f)

# Generate HTML
formatter = ReportFormatter()
formatter.generate_html_report(
    data['profile'],
    data['health_score'],
    data['recommendations'],
    data['top_posts'],
    'custom_report.html'
)
```

## Interpreting Results

### Health Score Grades
- **A (90-100)**: Excellent account health
- **B (80-89)**: Good account, room for improvement
- **C (70-79)**: Average, needs optimization
- **D (60-69)**: Poor engagement, significant changes needed
- **F (<60)**: Critical issues, major overhaul required

### Engagement Rate Benchmarks
- **>10%**: Excellent (celebrity level)
- **5-10%**: Very good (influencer level)
- **3-5%**: Good (typical creator)
- **1-3%**: Average
- **<1%**: Needs improvement

### Recommendation Priority
- **HIGH**: Implement immediately, high impact
- **MEDIUM**: Important for growth, medium impact
- **LOW**: Nice to have, lower impact

## Troubleshooting

### "Profile not found"
- Ensure the Instagram profile is public
- Check spelling of username (without @)
- Some profiles may have data restrictions

### Limited post data
- Private profiles show no post data
- Business accounts may have more detailed data
- Some data requires Instagram authentication (future feature)

### Slow performance
- Reduce `--posts` parameter for faster analysis
- First run takes longer as dependencies load
- Network connection affects scraping speed

## Tips for Best Results

1. **Fresh audit baseline**: Run audit before making changes
2. **Track over time**: Run audits monthly to measure progress
3. **Compare quarterly**: Use `compare` command to benchmark progress
4. **Apply recommendations**: Prioritize HIGH priority items first
5. **Re-audit after changes**: Measure impact of implementations

## Privacy & Compliance

- This tool only accesses publicly available Instagram data
- Always comply with Instagram's Terms of Service
- Respect robots.txt and rate limiting
- Don't use for automation that violates Instagram policies
- Consider authentication-based scraping for business use

## Future Features (Roadmap)

- Instagram API integration for authenticated data
- Scheduling for automated audits
- AI-powered caption suggestions
- Trend analysis and forecasting
- Audience sentiment analysis
- Custom competitor lists
- Email report delivery
