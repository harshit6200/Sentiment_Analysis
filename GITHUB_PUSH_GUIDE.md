# Step-by-Step Guide: Push to GitHub

## Prerequisites
1. GitHub account (create at https://github.com)
2. Git installed on your computer

## Step 1: Install Git (if not installed)

### Windows:
Download from: https://git-scm.com/download/win

### Verify installation:
```bash
git --version
```

## Step 2: Configure Git (First Time Only)

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

## Step 3: Create GitHub Repository

1. Go to https://github.com
2. Click "+" icon → "New repository"
3. Repository name: `Student_Sentiment_Analysis`
4. Description: "NLP-based student feedback sentiment analysis system"
5. Choose: Public or Private
6. DON'T initialize with README (we already have one)
7. Click "Create repository"

## Step 4: Initialize Local Git Repository

Open terminal in your project folder and run:

```bash
# Navigate to project directory
cd C:\Users\Harshit\Student_Sentiment_Analysis

# Initialize git repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Student Sentiment Analysis System"
```

## Step 5: Connect to GitHub

Replace `yourusername` with your actual GitHub username:

```bash
# Add remote repository
git remote add origin https://github.com/yourusername/Student_Sentiment_Analysis.git

# Verify remote
git remote -v
```

## Step 6: Push to GitHub

```bash
# Push to GitHub (first time)
git push -u origin master
```

Or if using main branch:
```bash
git branch -M main
git push -u origin main
```

## Step 7: Enter GitHub Credentials

When prompted:
- Username: Your GitHub username
- Password: Use Personal Access Token (not password)

### Create Personal Access Token:
1. GitHub → Settings → Developer settings
2. Personal access tokens → Tokens (classic)
3. Generate new token
4. Select scopes: `repo` (full control)
5. Copy the token
6. Use this token as password

## Step 8: Verify Upload

1. Go to https://github.com/yourusername/Student_Sentiment_Analysis
2. You should see all your files!

## Future Updates

After making changes:

```bash
# Check status
git status

# Add changes
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Common Issues

### Issue 1: Authentication Failed
**Solution:** Use Personal Access Token instead of password

### Issue 2: Remote already exists
**Solution:** 
```bash
git remote remove origin
git remote add origin https://github.com/yourusername/Student_Sentiment_Analysis.git
```

### Issue 3: Branch name mismatch
**Solution:**
```bash
git branch -M main
git push -u origin main
```

## Quick Commands Reference

```bash
# Check status
git status

# Add all files
git add .

# Commit with message
git commit -m "Your message"

# Push to GitHub
git push

# Pull from GitHub
git pull

# View commit history
git log

# Create new branch
git checkout -b feature-name

# Switch branch
git checkout branch-name
```

## Success!

Your project is now on GitHub! 🎉

Share your repository:
https://github.com/yourusername/Student_Sentiment_Analysis

## Next Steps

1. Add a LICENSE file
2. Update README with your GitHub username
3. Add screenshots/demo
4. Enable GitHub Pages (optional)
5. Add topics/tags to repository
6. Share with others!
