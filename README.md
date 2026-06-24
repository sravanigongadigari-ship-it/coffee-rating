# ☕ Coffee Rating Application

A voting app where users can rate their favourite coffee. Each vote updates the count in a SQLite database via Python Flask backend.

## Project Structure
```
coffeerating/
├── app.py              # Flask backend
├── requirements.txt    # Dependencies
├── coffee.db           # SQLite database (auto-created)
└── templates/
    └── index.html      # Frontend UI
```

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

## Features
- ✅ 8 coffee items preloaded in database
- ✅ Vote button updates count in SQLite instantly
- ✅ Live vote bar showing relative popularity
- ✅ Cards re-rank automatically after each vote
- ✅ Total votes counter and leaderboard

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Render the main page |
| GET | `/coffees` | Get all coffees with vote counts |
| POST | `/vote/<id>` | Increment vote for a coffee |
