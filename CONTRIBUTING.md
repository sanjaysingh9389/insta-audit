# Contributing to Instagram Audit Tool

## Development Setup

```bash
# Clone repository
git clone https://github.com/yourusername/insta-audit.git
cd insta-audit

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .
pip install -r requirements-dev.txt
```

## Project Structure

```
insta-audit/
├── insta_audit/
│   ├── __init__.py          # Package info
│   ├── __main__.py          # Entry point
│   ├── cli.py               # CLI commands
│   ├── scraper.py           # Data scraping
│   ├── analytics.py         # Metrics calculation
│   ├── recommendations.py   # AI recommendations
│   └── formatter.py         # Output formatting
├── setup.py                 # Installation config
├── requirements.txt         # Dependencies
├── README.md                # Quick start
├── USAGE_GUIDE.md          # Detailed usage
├── EXAMPLES.md             # Real examples
└── TROUBLESHOOTING.md      # Common issues
```

## Adding Features

### New Analysis Metric

1. Add calculation to `analytics.py`:
```python
def analyze_new_metric(self, data):
    # Your calculation here
    return result
```

2. Integrate into health score in `calculate_health_score()`

3. Add display to `formatter.py`

### New CLI Command

1. Add command in `cli.py`:
```python
@cli.command()
@click.argument('username')
def new_command(username: str):
    """Description"""
    # Implementation
    pass
```

2. Update README.md with usage
3. Test with: `python -m insta_audit new_command @testuser`

### New Recommendation Category

1. Add logic to `recommendations.py`:
```python
recommendations.append({
    'category': 'New Category',
    'priority': 'HIGH',
    'title': 'Title',
    'description': 'Details',
    'impact': 'Expected impact',
    'implementation': 'How to do it'
})
```

2. Test with audit command
3. Update EXAMPLES.md if applicable

## Testing

```bash
# Run tests
python -m pytest tests/

# Test specific command
python -m insta_audit audit @testuser

# Check code quality
pylint insta_audit/
```

## Code Style

- Follow PEP 8
- Use type hints
- Max line length: 100 characters
- Docstrings for all functions
- Comments for complex logic

## Before Submitting PR

1. Test all commands work
2. Update documentation
3. Add type hints
4. Follow code style
5. Test with real Instagram profiles

## Reporting Issues

Include:
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- System info (OS, Python version)
- Error logs/screenshots

## License

By contributing, you agree to license your work under the same license as the project.
