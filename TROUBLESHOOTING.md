# Troubleshooting Guide

## Common Issues & Solutions

### Issue: "Profile not found"

**Possible causes:**
- Username doesn't exist
- Profile is private
- Typo in username
- Account has been deleted

**Solutions:**
1. Verify the username on Instagram directly
2. Check spelling (no spaces, case-sensitive)
3. Ensure profile is public, not private
4. Wait 5-10 minutes if profile was just created
5. Try with @ symbol: `python -m insta_audit audit @username`

**Command:**
```bash
python -m insta_audit audit @correct_username
```

---

### Issue: "Could not extract data"

**Possible causes:**
- Instagram's website structure changed
- Network connectivity issues
- Rate limiting by Instagram
- Proxy/firewall blocking

**Solutions:**
1. Verify internet connection
2. Try again after 30 minutes (may be rate limited)
3. Check if Instagram website is accessible in browser
4. Try with fewer posts: `--posts 5`
5. Contact support if issue persists

**Debug:**
```bash
# Test with verbose output
python -m insta_audit audit @username -vv
```

---

### Issue: "Limited post data"

**Why this happens:**
- Private accounts show no data
- Business accounts have restrictions
- Instagram hides data for some profiles
- Only recent posts may be available

**Solutions:**
1. Use public profile for best results
2. Try with business account if you own it
3. Reduce post analysis count: `--posts 12`
4. Check if profile allows public data viewing

**Workaround:**
```bash
# Reduce scope for limited profiles
python -m insta_audit health @username
```

---

### Issue: Slow Performance

**Causes:**
- Analyzing too many posts (default is 12)
- Slow internet connection
- Multiple dependencies loading
- Heavy competitor comparison

**Solutions:**
1. Reduce post count: `--posts 10`
2. Check internet speed
3. Use lighter commands first
4. Compare fewer profiles: `compare @you @comp1 @comp2`

**Fast version:**
```bash
# Quick 30-second audit
python -m insta_audit health @username

# Lighter analysis
python -m insta_audit content @username --last 10
```

---

### Issue: "ModuleNotFoundError"

**Cause:**
Missing dependencies not installed

**Solutions:**
```bash
# Reinstall dependencies
pip install -r requirements.txt

# Or install specific package
pip install click

# Verify installation
pip list | grep insta
```

---

### Issue: Permission Denied on `.sh` files

**Cause:**
Setup script not executable

**Solutions:**
```bash
# Make script executable
chmod +x setup.sh

# Then run
./setup.sh

# Alternative: run with Python directly
python setup.py install
```

---

### Issue: Cannot write to output file

**Causes:**
- Invalid file path
- Permission denied
- Directory doesn't exist
- Disk full

**Solutions:**
```bash
# Create output directory first
mkdir -p audit_reports

# Specify full path
python -m insta_audit audit @user --output ./audit_reports/report.html

# Check permissions
ls -la audit_reports/

# Check disk space
df -h
```

---

### Issue: HTML Report not opening

**Causes:**
- File path issue
- Browser compatibility
- Corrupted file

**Solutions:**
```bash
# Verify file was created
ls -la report.html

# Check file size (should be > 1KB)
du -h report.html

# Try opening in different browser
open report.html  # macOS
xdg-open report.html  # Linux
start report.html  # Windows

# Or open from terminal
python -m http.server 8000
# Then visit http://localhost:8000/report.html
```

---

### Issue: JSON export shows incomplete data

**Causes:**
- Scraping was interrupted
- API limits reached
- Profile data restricted

**Solutions:**
1. Re-run the audit
2. Check JSON file size
3. Try analyzing fewer posts

**Verify:**
```bash
# Check JSON validity
python -c "import json; print(json.load(open('report.json')))"

# Pretty print for inspection
python -m json.tool report.json | head -50
```

---

### Issue: Comparison shows "N/A" for some profiles

**Causes:**
- One profile couldn't be fetched
- Private profile in comparison
- Data retrieval failed for that account

**Solutions:**
1. Verify all usernames are correct
2. Ensure all profiles are public
3. Try comparing fewer accounts
4. Re-run with timeout: `--timeout 60`

---

### Issue: Environment variable not working

**Cause:**
`.env` file not loaded properly

**Solutions:**
```bash
# Create proper .env file
cp .env.example .env
nano .env  # Edit with your values

# Verify .env is being read
python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('INSTAGRAM_USERNAME', 'NOT SET'))"
```

---

### Issue: Different results on re-run

**Why this happens:**
- Instagram data changes in real-time
- API returns updated metrics
- Cache isn't stored

**Note:**
This is normal behavior. Metrics like engagement and follower counts update constantly.

**To minimize variance:**
- Run audits at same time daily
- Track changes over time
- Average results over multiple runs

---

## Performance Optimization

### For Large-Scale Audits

```bash
# Audit multiple accounts in batch
for user in user1 user2 user3; do
    python -m insta_audit audit @$user --posts 12 --output "reports/${user}.json"
done
```

### For Detailed Analysis

```bash
# Comprehensive audit with all data
python -m insta_audit audit @username --posts 50 --output detailed.html
```

### For Quick Checks

```bash
# Fastest option
python -m insta_audit health @username

# Or health check only
python -m insta_audit health @username
```

## Debugging Commands

### Test Configuration
```bash
# Verify Python version
python --version

# Check installed packages
pip list | grep -E "(click|requests|beautifulsoup)"

# Verify Instagram access
python -c "import requests; print(requests.get('https://www.instagram.com').status_code)"
```

### Enable Verbose Output
```bash
# Most tools support verbose
python -m insta_audit audit @username -v
```

### Test Network
```bash
# Check if Instagram is accessible
curl -I https://www.instagram.com

# Test from Python
python -c "import requests; r = requests.get('https://www.instagram.com'); print(r.status_code)"
```

---

## Getting Help

### Information to provide when reporting issues:

1. **Command you ran:**
   ```bash
   python -m insta_audit audit @username
   ```

2. **Error message (full text):**
   Copy the complete error output

3. **System information:**
   ```bash
   python --version
   pip list | grep -E "(click|requests|beautifulsoup|insta)"
   uname -a
   ```

4. **What you tried:**
   List troubleshooting steps already attempted

5. **When it started:**
   - First time using tool?
   - Worked before?
   - Recently updated?

### Contact Support

- **GitHub Issues**: Report bugs or request features
- **Email**: Support at instagram-audit-tool.com
- **Discord**: Join community for real-time help

---

## FAQ

**Q: Is this tool free?**
A: Yes, completely free and open-source.

**Q: Does this violate Instagram's Terms of Service?**
A: Only if using for automation/spam. Regular auditing of public data is fine.

**Q: Can I audit private accounts?**
A: No, only public data is accessible. Private accounts return no data.

**Q: How often can I run audits?**
A: Frequently, but Instagram may rate-limit heavy scraping. Recommended: once per day per account.

**Q: Can I schedule automatic audits?**
A: Not built-in yet, but you can use cron (Linux/Mac) or Task Scheduler (Windows).

**Q: Is my data saved?**
A: Only locally in files you specify. Cloud backup not included.

**Q: What about authenticated access?**
A: Currently uses public data only. API integration planned for v2.0.

---

## Still Having Issues?

1. Check this guide completely
2. Search existing issues online
3. Consult README.md and USAGE_GUIDE.md
4. Report detailed issue with all info listed above
