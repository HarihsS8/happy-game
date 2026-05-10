# 🎮 Move Library System - Complete Documentation

## Overview

The Gaming Performance Analytics app now includes a comprehensive **Move Library System** that stores all possible moves in your game. This allows:

✅ Define game-wide move set  
✅ Store move properties (damage, accuracy, speed, cooldown, etc.)  
✅ Validate recorded moves against the move library  
✅ Track move effectiveness and statistics  
✅ Create custom game moves  
✅ Organize moves by category  
✅ Display available moves in the UI  

## What Was Added

### 1. Database Model (`GameMove`)
New SQLAlchemy model to store move information:

```python
class GameMove(db.Model):
    move_id        # Unique identifier
    name           # Display name
    category       # offensive/defensive/special/utility
    description    # What the move does
    base_damage    # Damage dealt
    cooldown_seconds  # Reuse cooldown
    energy_cost    # Energy required (-X = gain)
    accuracy       # Hit chance (0-1)
    speed          # Execution speed multiplier
    range_type     # melee/ranged/area
    properties     # Custom JSON for game logic
    counter_moves  # Moves that counter this
    is_active      # Whether move is available
```

### 2. API Endpoints (7 New Routes)

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/moves` | Get all available moves |
| GET | `/api/moves/<move_id>` | Get move details |
| GET | `/api/moves/category/<cat>` | Get moves by category |
| POST | `/api/moves` | Create new move |
| PUT | `/api/moves/<move_id>` | Update move |
| DELETE | `/api/moves/<move_id>` | Delete move (soft) |
| POST | `/api/moves/validate` | Check if move exists |

### 3. Frontend Features

**New "📚 Move Library" Tab**
- Browse all available moves
- View move properties (damage, accuracy, speed, range)
- Organize by categories (Offensive, Defensive, Special, Utility)
- Interactive move cards with descriptions

**Enhanced Game Session Tab**
- Dynamically load available moves from library
- Display move names from database
- Show tooltips with descriptions
- Validate moves against library

### 4. Default Moves (9 Total)

Automatically created when the app starts:

**Offensive (5)**
- attack: 15 dmg, basic hit
- critical: 35 dmg, 70% accuracy  
- skill: 20 dmg, ranged
- combo: 40 dmg, multi-hit
- counter: 25 dmg, counterattack

**Defensive (2)**
- defend: block damage (0 dmg)
- dodge: evade attacks (75% accuracy)

**Utility (2)**
- charge: build energy (-10 cost)
- heal: restore health (4s cooldown)

### 5. Documentation

**New Files:**
- `MOVE_LIBRARY_CONFIG.md` - Complete move configuration guide
- `API_DOCUMENTATION.md` - Detailed API reference
- `test_move_library.py` - Move library test script

## How to Use

### View Available Moves

```bash
# API call
curl http://localhost:5000/api/moves

# Python
import requests
response = requests.get('http://localhost:5000/api/moves')
moves = response.json()
print(f"Total moves: {moves['total_moves']}")
for move in moves['moves']:
    print(f"  - {move['name']}: {move['base_damage']} dmg")
```

### Add Custom Move

```bash
curl -X POST http://localhost:5000/api/moves \
  -H "Content-Type: application/json" \
  -d '{
    "move_id": "fireball",
    "name": "Fireball",
    "category": "offensive",
    "description": "Launch a fireball",
    "base_damage": 30.0,
    "cooldown_seconds": 2.5,
    "energy_cost": 12.0,
    "accuracy": 0.90,
    "speed": 0.9,
    "range_type": "ranged",
    "counter_moves": ["defend", "dodge"]
  }'
```

### Update Move

```bash
curl -X PUT http://localhost:5000/api/moves/attack \
  -H "Content-Type: application/json" \
  -d '{
    "base_damage": 20.0,
    "accuracy": 0.98
  }'
```

### Validate Move

```bash
curl -X POST http://localhost:5000/api/moves/validate \
  -H "Content-Type: application/json" \
  -d '{"move_id": "attack"}'
```

### View Move Details

```bash
curl http://localhost:5000/api/moves/attack
```

## Dashboard Features

### Move Library Tab
1. Browse all game moves organized by category
2. View detailed move statistics
3. See damage, accuracy, speed, energy cost
4. Check range type (melee/ranged/area)

### Game Session Tab  
1. Available moves loaded dynamically from database
2. Click moves to record during gameplay
3. Tooltip shows move description
4. Only records valid moves from library

## Database Integration

The move library is integrated with the analytics system:

- When you record a move, it references the `GameMove` table
- Move statistics are tracked automatically
- Predictions analyze move frequencies from library
- Strategies recommend moves from library

## File Structure

```
happy-game/
├── backend/
│   ├── models.py              # ✨ NEW: GameMove model
│   ├── app.py                 # ✨ NEW: 7 move endpoints
│   └── ...
├── frontend/
│   ├── app.js                 # ✨ NEW: Move Library tab
│   ├── index.html
│   └── ...
├── ml_models/
│   └── ...
├── MOVE_LIBRARY_CONFIG.md     # ✨ NEW: Configuration guide
├── API_DOCUMENTATION.md       # ✨ NEW: API reference
├── test_move_library.py       # ✨ NEW: Test script
└── ...
```

## Key Features

### 1. Game-Wide Move Definition
Define once, use everywhere. All players use the same move set.

### 2. Move Properties
- **Damage**: How much harm it causes (0-100+)
- **Accuracy**: Chance to hit (0.0-1.0 = 0-100%)
- **Speed**: Execution speed (1.0 = normal)
- **Cooldown**: Time before reuse (seconds)
- **Energy**: Cost to use (-X = gain energy)

### 3. Categories
- **Offensive**: Attack/damage moves
- **Defensive**: Block/dodge/protect
- **Special**: Mixed effects
- **Utility**: Support/non-combat

### 4. Counter System
Define which moves counter which other moves. Used for strategy recommendations.

### 5. Custom Properties
Store any custom JSON for game-specific logic:
```python
"properties": {
    "element": "fire",
    "effect": "burn",
    "burn_chance": 0.3,
    "burn_duration": 2.0
}
```

## Testing

Run the included test script:

```bash
python test_move_library.py
```

Output shows:
- Total moves in library
- Moves organized by category
- Move properties (damage, accuracy, speed)
- Validation tests
- Add/delete functionality

## Advanced Usage

### Get Moves by Category
```python
import requests

response = requests.get('http://localhost:5000/api/moves/category/offensive')
offensive_moves = response.json()
```

### Manage Move Lifecycle
```python
# List all
requests.get('/api/moves')

# Get details
requests.get('/api/moves/attack')

# Create
requests.post('/api/moves', json=new_move)

# Update
requests.put('/api/moves/attack', json={...})

# Deactivate
requests.delete('/api/moves/old_move')

# Validate
requests.post('/api/moves/validate', json={'move_id': 'attack'})
```

### Combine with Analytics
```python
# Get player's top moves from analytics
GET /api/analytics/player/player1
# Response includes top_moves -> used from move library

# Predict opponent's next move
POST /api/predict/opponent-move/opponent1
# Prediction uses moves from library

# Get optimized strategy
POST /api/strategies/optimize
# Strategy recommends moves from library
```

## Performance

- Moves loaded efficiently from database
- Caching can be added if needed
- Supports hundreds to thousands of moves
- Query by ID is instant (indexed)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Moves not showing | Ensure Flask app has started (initializes moves) |
| Can't record move | Validate move exists: `POST /api/moves/validate` |
| Move properties not saving | Check JSON syntax in `properties` field |
| Duplicate moves | Check `move_id` is unique before creation |

## Next Steps

1. ✅ Browse move library in dashboard
2. ✅ Record games with library moves
3. ✅ Add custom moves via API
4. ✅ Track move effectiveness
5. ✅ Get strategy recommendations based on moves
6. 🚀 Build game-specific move sets
7. 🚀 Integrate with multiplayer
8. 🚀 Add move balancing tools

## API Examples

### Create Fantasy Move Set
```python
import requests

moves = [
    {"move_id": "slash", "name": "Slash", "category": "offensive", ...},
    {"move_id": "shield", "name": "Shield", "category": "defensive", ...},
    {"move_id": "fireball", "name": "Fireball", "category": "offensive", ...},
]

for move in moves:
    requests.post('/api/moves', json=move)
```

### Update Move Balance
```python
# Buff a weak move
requests.put('/api/moves/weak_move', json={
    "base_damage": 25.0,
    "accuracy": 0.95
})

# Nerf an overpowered move
requests.put('/api/moves/strong_move', json={
    "base_damage": 15.0,
    "cooldown_seconds": 5.0
})
```

### Analyze Move Usage
```python
# Get all offensive moves
response = requests.get('/api/moves/category/offensive')

# Filter by effectiveness
moves = response.json()['moves']
viable_moves = [m for m in moves if m['accuracy'] > 0.7]
```

---

**Move Library System Ready! 🎮**

Your game now has a complete move management system. Start creating and tracking moves!

See `MOVE_LIBRARY_CONFIG.md` for detailed customization guide.
See `API_DOCUMENTATION.md` for complete API reference.
