# 💸 Expense Tracker

A full-stack expense tracking web app built with **Python (Flask)** + **SQLite** backend and a clean **HTML/CSS/JS** frontend with Chart.js visualizations.

## Features
- ➕ Add expenses with title, amount, category & date
- 🗑️ Delete expenses instantly
- 📊 Live donut chart showing spending by category
- 💰 Running total across all expenses
- 💾 Persistent storage with SQLite (survives restarts)
- 📱 Responsive grid layout

## Tech Stack
| Layer    | Tech                   |
|----------|------------------------|
| Backend  | Python, Flask          |
| Database | SQLite (built-in)      |
| Frontend | HTML, CSS, JS          |
| Charts   | Chart.js (CDN)         |

## Setup & Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run (database is auto-created on first launch)
python app.py

# 4. Open in browser
# http://127.0.0.1:5000
```

## API Endpoints

| Method | Endpoint              | Description          |
|--------|-----------------------|----------------------|
| GET    | `/expenses`           | List all expenses    |
| POST   | `/expenses`           | Add new expense      |
| DELETE | `/expenses/<id>`      | Delete an expense    |
| GET    | `/summary`            | Category totals      |

## Project Structure
```
expense-tracker/
├── app.py              # Flask backend + SQLite logic
├── expenses.db         # Auto-generated SQLite database
├── requirements.txt
├── templates/
│   └── index.html      # Frontend (HTML/CSS/JS + Chart.js)
└── README.md
```

## What I Learned
- Designing and querying a SQLite database with Python
- Building a RESTful API with Flask
- Using Chart.js to visualize data dynamically
- Connecting a JS frontend to a Python backend via `fetch()`
- CRUD operations (Create, Read, Delete)
