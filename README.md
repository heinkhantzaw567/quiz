# CPS 633 Security Quiz - Web Application

A web-based quiz application for CPS 633 Computer Security course.

## 🚀 Quick Start - GitHub Pages Deployment

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit - CPS 633 Quiz"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git push -u origin main
```

### Step 2: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click **Settings**
3. Click **Pages** in the left sidebar
4. Under "Source", select **main** branch
5. Click **Save**
6. Your site will be live at: `https://YOUR-USERNAME.github.io/YOUR-REPO-NAME/`

## 📁 Files Structure
- `index.html` - Main HTML page
- `styles.css` - Styling
- `app.js` - Frontend JavaScript (runs in browser, no server needed)
- `questions.csv` - Question database (160 questions)

## ✨ Features
- 50 random questions from 160 total (customizable)
- Real-time feedback
- Score tracking
- Responsive design
- Progress bar
- Works completely offline/static (no server needed)

## 🎮 How to Use
1. Open the website
2. Choose number of questions (default: 50)
3. Click "Start Quiz"
4. Answer questions
5. View your score and grade

## 🛠️ Local Testing
Simply open `index.html` in your browser or use:
```bash
python -m http.server 8000
```
Then visit: http://localhost:8000

## 📝 Updating Questions
Edit `questions.csv` with your questions in this format:
```
Question,OptionA,OptionB,OptionC,OptionD,Answer
"Your question text",Option 1,Option 2,Option 3,Option 4,A
```
