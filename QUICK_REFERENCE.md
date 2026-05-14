# Instagram Audit Tool - Quick Reference Card

## Installation
```bash
pip install -r requirements.txt
python -m insta_audit --help
```

## Basic Commands

| Command | Purpose | Speed |
|---------|---------|-------|
| `audit @user` | Full account analysis | ~30 seconds |
| `health @user` | Quick health score | ~10 seconds |
| `compare @u1 @u2 @u3` | Compare profiles | ~30 seconds |
| `content @user --last 20` | Content analysis | ~20 seconds |
| `hashtags @user` | Hashtag strategy | ~20 seconds |

## Most Used Options

```bash
# Analyze 30 posts instead of 12
--posts 30

# Export as HTML report
--output report.html --format html

# Compare 5 competitors
compare @you @c1 @c2 @c3 @c4

# Get top 10 posts
content @username --last 10

# Show hashtag suggestions
hashtags @username --suggestions
```

## One-Liners

```bash
# Full audit with HTML export
python -m insta_audit audit @username --posts 30 --output report.html --format html

# Weekly competitor check
python -m insta_audit compare @you @comp1 @comp2 --posts 20

# Monthly content review
python -m insta_audit content @you --last 50 --suggestions

# Quick health check
python -m insta_audit health @you
```

## Priority-Based Implementation

### Do This Week (HIGH Priority)
1. Post 3-5x per week instead of current frequency
2. Add CTAs to every caption
3. Fix weak hashtags from hashtag analysis

### Do This Month (MEDIUM Priority)
1. Optimize bio
2. Add link in bio
3. Diversify content (add Reels)

### Do This Quarter (LOW Priority)
1. Competitive benchmarking
2. Audience analysis
3. Trend experimentation

## Health Score Guide

| Score | Grade | Status | Action |
|-------|-------|--------|--------|
| 90-100 | A | Excellent | Maintain strategy |
| 80-89 | B | Good | Minor optimizations |
| 70-79 | C | Average | Implement recommendations |
| 60-69 | D | Poor | Major changes needed |
| <60 | F | Critical | Complete overhaul |

## Engagement Rate Benchmarks

| Rate | Performance | Insight |
|------|-------------|---------|
| >10% | Celebrity | World-class engagement |
| 5-10% | Influencer | Strong following |
| 3-5% | Creator | Healthy account |
| 1-3% | Average | Room for growth |
| <1% | Low | Needs improvement |

## Interpretation Quick Tips

- **Posting Frequency < 2/week** → Increase posts
- **Engagement Rate < 3%** → Improve captions & CTAs
- **Caption Quality < 0.6** → Add hashtags, emojis, CTAs
- **Few Reels** → Add video content
- **Weak Bio** → Add keywords & link

## File Outputs

```
audit_reports/
├── report.html          ← Open in browser
├── report.json          ← Parse with Python
└── report.txt           ← View in terminal
```

## Common Workflows

### New Account Setup
```bash
python -m insta_audit health @newaccount  # Check weekly
# Monitor against target account
python -m insta_audit compare @you @target
```

### Growing Account
```bash
# Monthly comprehensive audit
python -m insta_audit audit @you --posts 50 --output monthly_report.html

# Quarterly competitor analysis
python -m insta_audit compare @you @top3 @top5 @top10
```

### Business Account
```bash
# Weekly content review
python -m insta_audit content @business --last 15

# Monthly strategy audit
python -m insta_audit audit @business --posts 30
```

### Recovery/Turnaround
```bash
# Detailed initial audit
python -m insta_audit audit @struggling --posts 50 --output baseline.html

# Implement all HIGH priority recommendations

# Re-audit after 2 weeks
python -m insta_audit audit @struggling --posts 50 --output week2.html

# Compare: before vs after
# Check improvements in engagement_rate, health_score
```

## Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| Profile not found | Check spelling, ensure public |
| Slow performance | Reduce `--posts` count |
| No post data | Try public profile |
| Output file error | Create directory first |
| Module errors | Run `pip install -r requirements.txt` |

## Performance Tips

```bash
# Fastest
python -m insta_audit health @user

# Standard (recommended)
python -m insta_audit audit @user

# Comprehensive
python -m insta_audit audit @user --posts 50
```

## Export Tips

```bash
# For presentations
--format html  # Opens in browser

# For analysis
--format json  # Load in Python/Excel

# For quick review
--format txt   # Terminal output
```

## Data You Get

- Account metrics (followers, engagement, frequency)
- Content performance breakdown
- Hashtag effectiveness analysis
- Competitor benchmarking
- 8+ actionable recommendations
- Health score (0-100)
- Top/worst performing posts

## Next Steps After Audit

1. ✅ Note current health score
2. 📋 Pick top 3 HIGH priority recommendations
3. ⚡ Implement changes
4. ⏰ Wait 2-4 weeks
5. 🔄 Re-audit and compare
6. 📈 Track improvements

---

**Version:** 1.0.0  
**Last Updated:** April 2026  
**For Help:** See TROUBLESHOOTING.md
