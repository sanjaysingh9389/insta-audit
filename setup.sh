#!/bin/bash

# Instagram Audit Tool - Quick Start Guide
# This script sets up and demonstrates the tool

echo "🚀 Instagram Audit Tool - Setup"
echo "================================"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create output directory
mkdir -p audit_reports

echo ""
echo "✅ Setup complete!"
echo ""
echo "📚 Available Commands:"
echo ""
echo "  python -m insta_audit audit @username"
echo "    → Run complete account audit"
echo ""
echo "  python -m insta_audit health @username"
echo "    → Get quick health score"
echo ""
echo "  python -m insta_audit compare @user1 @user2 @user3"
echo "    → Compare multiple accounts"
echo ""
echo "  python -m insta_audit content @username --last 20"
echo "    → Analyze content performance"
echo ""
echo "  python -m insta_audit hashtags @username --suggestions"
echo "    → Analyze hashtag strategy"
echo ""
echo "Example Usage:"
echo "  python -m insta_audit audit @cristiano --posts 30 --output report.html --format html"
echo ""
