# 🎮 Gaming Performance Analytics & Strategy Optimizer

A comprehensive application that collects gamer data about past performance and moves, then predicts opponent moves, optimizes your own moves, and develops strategies to increase your win rate.

## Features

### 📊 Data Collection
- **Game Session Recording**: Track all games with detailed move-by-move recording
- **Move Analytics**: Record move types, outcomes, and effectiveness
- **Performance Metrics**: Automatic calculation of win rates, scores, and game statistics

### � Move Library System
- **Predefined Move Database**: Store all possible moves in the game
- **Move Properties**: Track damage, accuracy, speed, cooldown, energy cost
- **Move Categories**: Organize moves by type (offensive, defensive, special, utility)
- **Counter Moves**: Define which moves counter other moves
- **Custom Moves**: Add game-specific moves and modify existing ones
- **Move Validation**: Ensure recorded moves are valid game moves
- **Move Pattern Recognition**: Analyze opponent's preferred moves and patterns
- **Predictive AI**: Predict opponent's next moves using ML algorithms
- **Confidence Scoring**: Get confidence levels for predictions
- **Contextual Analysis**: Adjust predictions based on game phase and position

### ♟️ Strategy Optimization
- **Head-to-Head Analysis**: Optimize strategies for specific opponents
- **Winning Move Identification**: Identify which moves work best against each opponent
- **Dynamic Recommendations**: Get real-time tactical recommendations
- **Win Rate Improvement**: Calculate expected improvement from recommended strategies

### 📈 Performance Improvement
- **Personalized Suggestions**: Get improvement strategies based on your playstyle
- **Weakness Identification**: Automatic detection of weak areas in gameplay
- **Progress Tracking**: Monitor improvements over time
- **Playstyle Analysis**: Determine if you're aggressive, defensive, or balanced

### 📈 Comprehensive Dashboard
- Real-time performance metrics
- Visual win rate indicators
- Opponent profile analysis
- Strategy recommendations
- Improvement tracking

## Project Structure

```
happy-game/
├── backend/
│   ├── app.py              # Flask API server
│   ├── models.py           # Database models
│   └── __init__.py
├── ml_models/
│   ├── prediction_engine.py    # Opponent move prediction
│   ├── strategy_optimizer.py   # Strategy optimization
│   └── __init__.py
├── frontend/
│   ├── index.html          # Dashboard HTML
│   ├── app.js              # React dashboard app
├── data/                   # Data storage
├── requirements.txt        # Python dependencies
└── README.md
```

## Installation

### Prerequisites
- Python 3.8+
- pip
- Modern web browser

### Setup

1. **Clone/Extract the repository**
```bash
cd happy-game
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the backend API**
```bash
cd backend
python app.py
```

The API will start on `http://localhost:5000`

4. **Open the frontend dashboard**

Open `frontend/index.html` in your web browser or serve via a local HTTP server:

```bash
# Option 1: Using Python (in frontend directory)
python -m http.server 8000

# Option 2: Using Node.js http-server if installed
http-server -p 8000
```

Then visit `http://localhost:8000`

## API Endpoints

### Game Sessions
- **POST** `/api/session` - Create new game session
- **POST** `/api/session/<id>/move` - Record a move
- **PUT** `/api/session/<id>/end` - End game session

### Move Library
- **GET** `/api/moves` - Get all available moves
- **GET** `/api/moves/<move_id>` - Get move details
- **GET** `/api/moves/category/<category>` - Get moves by category
- **POST** `/api/moves` - Create new move
- **PUT** `/api/moves/<move_id>` - Update move
- **DELETE** `/api/moves/<move_id>` - Delete move
- **POST** `/api/moves/validate` - Validate if move exists

### Analytics
- **GET** `/api/analytics/player/<player_id>` - Get player statistics
- **GET** `/api/analytics/opponent/<opponent_id>` - Get opponent profile

### Predictions
- **POST** `/api/predict/opponent-move/<opponent_id>` - Predict next opponent move

### Strategies
- **POST** `/api/strategies/optimize` - Get optimized strategy
- **POST** `/api/strategies/suggest` - Get improvement suggestions

## Usage Guide

### 1. Recording a Game Session

1. Enter your Player ID and Opponent ID in the dashboard
2. Go to the "Game Session" tab
3. Click "Start Game Session" to begin recording
4. Click each move type as you play (attack, defend, skill, dodge, counter, combo)
5. End the game by clicking your result (Win/Draw/Loss)

### 2. Analyzing Performance

1. Go to the "Overview" tab to see your stats
2. Review your top moves and win rate
3. Check opponent's favorite moves and patterns

### 3. Getting Move Predictions

1. Go to the "Predictions" tab
2. Click "Predict Next Move" to see what the opponent is likely to do
3. View confidence levels and alternative predictions

### 4. Optimizing Strategy

1. Go to the "Strategies" tab
2. Click "Optimize Strategy" to get tactics specific to your opponent
3. Review recommended moves to use and moves to avoid
4. Read key tactics for maximum advantage

### 5. Improvement Planning

1. Go to the "Improvements" tab
2. Click "Generate Improvement Plan"
3. Follow personalized strategies based on your playstyle
4. Track expected win rate improvement

## How It Works

### Prediction Algorithm
1. Collects all past moves by opponent
2. Analyzes move sequences and patterns
3. Calculates probability distribution
4. Applies contextual adjustments (game phase, score)
5. Returns top prediction with confidence score

### Strategy Optimization
1. Analyzes winning vs losing moves
2. Identifies opponent patterns
3. Generates strategy name based on dominant winning moves
4. Creates tactical recommendations
5. Calculates expected win rate improvement

### Improvement Suggestions
1. Determines your playstyle (aggressive/defensive/balanced)
2. Identifies weak areas in your gameplay
3. Generates personalized improvement suggestions
4. Calculates expected improvement for each strategy

## Database

The app uses SQLite by default (`gaming_analytics.db`). Tables include:
- **game_sessions**: Records of all games played
- **player_moves**: Individual moves within each session
- **opponent_profiles**: Opponent playing patterns
- **game_strategies**: Recommended strategies per matchup
- **player_profiles**: Player statistics and preferences

## Customization

### Adding Custom Moves
The app comes with 8 default moves. Add more using the API:

```bash
curl -X POST http://localhost:5000/api/moves \
  -H "Content-Type: application/json" \
  -d '{
    "move_id": "fireball",
    "name": "Fireball",
    "category": "offensive",
    "description": "Launch a ball of fire at the opponent",
    "base_damage": 30.0,
    "cooldown_seconds": 2.5,
    "energy_cost": 12.0,
    "accuracy": 0.90,
    "speed": 0.9,
    "range_type": "ranged",
    "counter_moves": ["defend", "dodge"],
    "properties": {"element": "fire", "effect": "burn"}
  }'
```

Or via Python:

```python
import requests

new_move = {
    "move_id": "powerslash",
    "name": "Power Slash",
    "category": "offensive",
    "description": "A powerful sword slash",
    "base_damage": 35.0,
    "cooldown_seconds": 2.0,
    "energy_cost": 15.0,
    "accuracy": 0.85,
    "speed": 1.3,
    "range_type": "melee",
    "counter_moves": ["defend", "counter"]
}

response = requests.post(
    'http://localhost:5000/api/moves',
    json=new_move
)
print(response.json())
```

### Move Properties Explained

- **move_id**: Unique identifier (used in code/API)
- **name**: Display name (shown in UI)
- **category**: Type of move (offensive, defensive, special, utility)
- **description**: What the move does
- **base_damage**: Damage dealt (0 for non-damage moves)
- **cooldown_seconds**: Time before move can be used again
- **energy_cost**: Energy/mana required (-X to gain energy)
- **accuracy**: Chance of hitting (0.0-1.0)
- **speed**: Execution speed multiplier (1.0 = normal)
- **range_type**: melee, ranged, or area
- **counter_moves**: List of moves that counter this one
- **properties**: Custom JSON properties for game logic

### View All Moves

```bash
# Get all moves
curl http://localhost:5000/api/moves

# Get moves by category
curl http://localhost:5000/api/moves/category/offensive

# Get move details
curl http://localhost:5000/api/moves/attack

# Validate a move
curl -X POST http://localhost:5000/api/moves/validate \
  -H "Content-Type: application/json" \
  -d '{"move_id": "attack"}'
```

### Modify Existing Moves

```bash
# Update a move
curl -X PUT http://localhost:5000/api/moves/attack \
  -H "Content-Type: application/json" \
  -d '{
    "base_damage": 20.0,
    "accuracy": 0.95
  }'

# Delete a move (soft delete)
curl -X DELETE http://localhost:5000/api/moves/old_move
```

### Adding Custom Move Types
Edit `frontend/app.js` in the move buttons array to change displayed names:
```javascript
{['attack', 'defend', 'skill', 'dodge', 'counter', 'combo'].map(move => ...)}
```

### Adjusting Move Balance
Modify move properties in the database to balance gameplay:
- Increase `base_damage` and decrease `accuracy` for high-risk moves
- Add `cooldown_seconds` to prevent move spam
- Adjust `energy_cost` to limit move frequency

## Performance Metrics

### Win Rate
Percentage of games won out of total games played.

### Move Effectiveness
Based on outcome distribution (hits, misses, blocks, etc.).

### Strategy Effectiveness
Based on actual game results when using recommended strategies.

## Troubleshooting

### "Insufficient Data" Error
- Play at least 5 games first to gather prediction data
- Record opponent moves for prediction accuracy

### Predictions Not Available
- Make sure opponent has recorded games
- Try with different opponent ID

### API Connection Error
- Ensure Flask backend is running on port 5000
- Check that API base URL is correct in dashboard

## Technology Stack

### Backend
- **Flask**: Web framework
- **SQLAlchemy**: Database ORM
- **NumPy/Scikit-learn**: ML algorithms
- **Pandas**: Data analysis

### Frontend
- **React**: UI framework
- **Chart.js**: Data visualization
- **Vanilla JavaScript**: Core functionality

## Future Enhancements

- [ ] Real-time multiplayer integration
- [ ] Advanced ML models (LSTM, Neural Networks)
- [ ] Mobile app
- [ ] Competitive ranking system
- [ ] Replay analysis tool
- [ ] Team-based analytics
- [ ] Tournament tracking
- [ ] Community strategy sharing

## License

MIT License - Create, modify, and distribute freely.

## Support

For issues or feature requests, create an issue in the repository.

---

**Happy Gaming! 🎮 Good luck increasing your win rate!**
