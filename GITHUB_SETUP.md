# GitHub Setup Instructions

## Quick Setup (After Git Installation)

### Step 1: Restart PowerShell
Close and reopen PowerShell so Git is recognized.

### Step 2: Run the Setup Script
Double-click `git-setup.bat` in the project folder, OR run:
```bash
cd C:\Users\Ljubomir\React\python-chatbot
git-setup.bat
```

### Step 3: Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `python-chatbot` (or your preferred name)
3. Description: "AI Chatbot with Flask backend and OpenAI integration"
4. Keep it **Public** (for portfolio visibility)
5. **DO NOT** check "Add README" or "Add .gitignore"
6. Click **Create repository**

### Step 4: Connect to GitHub
Copy and run the commands GitHub shows (replace `yourusername` with your actual GitHub username):

```bash
git remote add origin https://github.com/yourusername/python-chatbot.git
git push -u origin main
```

### Step 5: Verify
Visit your repository on GitHub and confirm all files are uploaded (except `.env`!)

---

## Manual Setup (If Script Doesn't Work)

Open PowerShell in the project folder:

```bash
cd C:\Users\Ljubomir\React\python-chatbot

# Initialize repository
git init

# Add all files (respects .gitignore)
git add .

# Create initial commit
git commit -m "Initial commit: AI Chatbot with Flask and OpenAI integration"

# Rename branch to main
git branch -M main

# Add GitHub remote (replace yourusername)
git remote add origin https://github.com/yourusername/python-chatbot.git

# Push to GitHub
git push -u origin main
```

---

## Important Security Checks ✅

Before pushing, verify your API key is protected:

```bash
# This should show nothing (or .env.example only)
git status | findstr ".env"

# Check .gitignore exists
type .gitignore
```

Your `.env` file should **NOT** appear in the git status. If it does, DO NOT push!

---

## Portfolio Tips 🌟

1. **Add a screenshot** - Take a screenshot of the chatbot and add to README
2. **Update README** - Add your GitHub username and portfolio link
3. **Pin repository** - Pin this repo on your GitHub profile for visibility
4. **Add topics** - Add topics: `python`, `flask`, `openai`, `chatbot`, `portfolio`
5. **Enable GitHub Pages** (optional) - For live demo

---

## Troubleshooting

### "Git not recognized"
- Restart PowerShell/Terminal after installing Git
- Or add Git to PATH: `C:\Program Files\Git\cmd`

### "Permission denied"
- Make sure you're logged into GitHub in your browser
- Set up Git credentials:
  ```bash
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  ```

### ".env file appears in git status"
- Run: `git rm --cached backend/.env`
- Verify .gitignore contains `.env`
- Commit: `git commit -m "Remove .env from tracking"`
