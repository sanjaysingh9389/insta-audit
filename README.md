# Instagram Audit Tool

A powerful CLI tool for comprehensive Instagram account analysis, engagement tracking, content optimization, and competitor benchmarking.

## Features

✨ **Core Capabilities:**
- **Account Health Score** - Analyze follower growth, engagement rates, posting consistency
- **Content Performance Analytics** - Track reach, impressions, saves, shares per post
- **Hashtag Analysis** - Identify top-performing hashtags and optimization opportunities
- **Caption Optimization** - AI-powered recommendations for better engagement
- **Competitor Analysis** - Benchmark against competitors and identify gaps
- **Audience Demographics** - Understand follower composition and behavior patterns
- **Actionable Recommendations** - Get specific, data-driven optimization strategies

## Installation

```bash
git clone <repo>
cd insta-audit
pip install -r requirements.txt
```

## Quick Start

```bash
# Analyze a profile
python -m insta_audit audit @sername

# Get health score only
python -m insta_audit health @username

# Compare with competitors
python -m insta_audit compare @username @competitor1 @competitor2

# Generate full report
python -m insta_audit report @username --output report.json

# Analyze content performance
python -m insta_audit content @username --last 20

# Hashtag analysis
python -m insta_audit hashtags @username --suggestions
```

## Usage Examples

### Full Account Audit
```bash
python -m insta_audit audit @your_handle
```

### Generate HTML Report
```bash
python -m insta_audit report @your_handle --format html --output report.html
```

### Competitor Benchmarking
```bash
python -m insta_audit compare @you @competitor1 @competitor2 @competitor3
```

### Content Strategy Analysis
```bash
python -m insta_audit content @your_handle --last 30 --analyze-captions --optimize
```

## Configuration

Create a `.env` file for configuration:

```
INSTAGRAM_USERNAME=optional_username
INSTAGRAM_PASSWORD=optional_password
OUTPUT_DIR=./audit_reports
VERBOSE=true
```

## Output

Reports include:
- Account health metrics (0-100 score)
- Content performance breakdown
- Engagement trends
- Hashtag effectiveness
- Competitor comparison
- Top recommendations prioritized by impact

## Requirements

- Python 3.9+
- Internet connection
- Public Instagram profile access

## Note

This tool uses public Instagram data. Always respect Instagram's Terms of Service and robots.txt when scraping.
