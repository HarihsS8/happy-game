# 🎮 Quick Start Guide

## One-Command Setup

### For Linux/Mac:
```bash
# Install dependencies
pip install -r requirements.txt

# Start backend (Terminal 1)
python backend/app.py

# Start frontend (Terminal 2)
cd frontend && python -m http.server 8000

# Generate sample data (Terminal 3 - optional)
python generate_sample_data.py
```

### For Windows:
```bash
# Install dependencies
pip install -r requirements.txt

# Start backend (Terminal 1)
python backend/app.py

# Start frontend (Terminal 2)
cd frontend
python -m http.server 8000

# Generate sample data (Terminal 3 - optional)
python generate_sample_data.py
```

## Access the App

1. **Backend API**: http://localhost:5000
2. **Frontend Dashboard**: http://localhost:8000

## Demo User IDs

Use these IDs to test with sample data (after running `generate_sample_data.py`):
- **Player ID**: `player_demo_001`
- **Opponent ID**: `opponent_demo_001`

Or create your own using any string values.

## Key Features to Try

### 1️⃣ Record a Game Session
- Go to "Game Session" tab
- Click "Start Game Session"
- Click move buttons to record (attack, defend, skill, etc.)
- End the game with your result

### 2️⃣ View Your Performance
- Check "Overview" tab for stats and top moves
- See your win rate with visual progress bar

### 3️⃣ Get Opponent Insights
- See opponent's favorite moves
- View move distribution patterns

### 4️⃣ Predict Opponent Moves
- Go to "Predictions" tab
- Click "Predict Next Move"
- View confidence levels and alternatives

### 5️⃣ Get Strategy Recommendations
- Go to "Strategies" tab
- Click "Optimize Strategy"
- See best moves and tactics for your opponent

### 6️⃣ Win Rate Improvement
- Go to "Improvements" tab
- Generate improvement plan based on your playstyle
- Get personalized strategies

## Database

- Location: `backend/gaming_analytics.db`
- Type: SQLite
- Auto-created on first run
- Contains all game sessions, moves, and player data

## Troubleshooting

**API Connection Error?**
- Ensure backend is running on port 5000
- Check console for error messages

**No data showing?**
- Generate sample data: `python generate_sample_data.py`
- Or start recording your own games

**Frontend won't load?**
- Try different port: `python -m http.server 9000`
- Clear browser cache
- Check browser console for errors

## API Documentation

See [README.md](README.md) for complete API endpoint documentation.

## Next Steps

1. ✅ Install & run the app
2. 📊 Generate sample data or record your first game
3. 🔮 Use predictions to improve your strategy
4. 📈 Track your win rate improvements
5. 🏆 Compete and track progress!

---

**Ready? Go beat your opponents! 🎮**
