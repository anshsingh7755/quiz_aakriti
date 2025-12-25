# Online Quiz System - Project Documentation

**Student:** Aakriti | **Registration:** 167855 | **Roll:** 289 | **Centre:** NIELIT Shimla | **Session:** 2025-26

## Overview
Interactive web-based quiz application with 5 categories and 30 questions. Features user authentication, real-time scoring, and responsive design for all devices.

## Technology Stack
| Layer | Technology | Purpose |
|-------|-----------|---------|
| Backend | Flask 3.0.0 | REST API, Session Management |
| Frontend | JavaScript ES6+ | Dynamic UI, AJAX Requests |
| Styling | CSS3 Gradients | Mobile-First Responsive Design |
| Server | Werkzeug 3.0.0 | Production WSGI Server |
| Deployment | Vercel | Serverless Cloud Hosting |

## Features
- **5 Quiz Categories:** General Knowledge, Technology & AI, AI & Machine Learning, Current Events, Business & Economics (6 questions each)
- **User Authentication:** Secure login (demo: student1/password123)
- **Real-Time Scoring:** Instant calculation with instant feedback
- **Performance Badges:** Excellent (90-100%), Good (80-89%), Average (70-79%), Poor (<70%)
- **Responsive Design:** Desktop, Tablet, Mobile compatible
- **Session Management:** Secure user data storage

## Architecture

### Backend (app.py - 85 lines)
```
QUIZ_DATABASE (5 categories × 6 questions)
├── Flask Routes (7 endpoints)
│   ├── GET / (Home)
│   ├── POST /login (Authentication)
│   ├── GET /quiz (Quiz page)
│   ├── GET /api/quiz/<category> (Get questions)
│   ├── POST /api/submit (Submit answers)
│   ├── GET /result (Results page)
│   └── GET /logout (Logout)
└── Session Storage (User scores & answers)
```

### Frontend (quiz.js - 68 lines)
```
Quiz Interface
├── startQuiz(category) - Fetch questions via AJAX
├── showQuiz(category, questions) - Render UI
├── updateProgress() - Progress bar
├── submitQuiz() - Submit answers
└── back() - Return to categories
```

### File Structure
```
app/ → app.py (Flask backend)
static/ → css/style.css, js/quiz.js (Frontend assets)
templates/ → login.html, quiz.html, result.html (UI)
vercel.json → Deployment config
```

## Code Optimization
- **Backend:** 251 → 85 lines (66% reduction)
- **Frontend:** 134 → 68 lines (49% reduction)
- **Questions:** 16 → 30 (87.5% increase)
- **Categories:** 4 → 5 (Added AI & ML)

## Setup & Deployment

### Local Setup
1. Extract all files
2. Run: `run.bat` OR `python app/app.py`
3. Navigate to: http://localhost:5000
4. Login: student1 / password123

### Production (Vercel)
1. Push to GitHub: `git push origin main`
2. Connect repository to Vercel (auto-deploys on push)
3. Access via live URL

## Key Learning Outcomes
✓ Full-stack web development | ✓ REST API design | ✓ Authentication & Sessions
✓ Responsive web design | ✓ Code optimization | ✓ Cloud deployment | ✓ Performance optimization

## Dependencies
- Flask 3.0.0
- Werkzeug 3.0.0
- Python 3.8+

## Demo Credentials
| Username | Password |
|----------|----------|
| student1 | password123 |
| student2 | password123 |
| student3 | password123 |

## Project Status
✅ Complete and production-ready for O-Level submission
