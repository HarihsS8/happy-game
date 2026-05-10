"""
API documentation for Gaming Performance Analytics & Strategy Optimizer
"""

# Gaming Performance Analytics API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
Currently no authentication required. (Can be added with JWT in future)

---

## Endpoints

### Health Check
**GET** `/health`
- Checks if the API is running
- Response: `{ "status": "healthy", "timestamp": "..." }`

---

## Game Sessions

### Create Game Session
**POST** `/session`
- Create a new game session
- Body:
  ```json
  {
    "player_id": "string",
    "opponent_id": "string",
    "game_type": "string (optional)",
    "metadata": {} (optional)
  }
  ```
- Response: `{ "session_id": int, "status": "created", "created_at": "..." }`

### Record Move in Session
**POST** `/session/<id>/move`
- Record a move made during a game
- Body:
  ```json
  {
    "player_id": "string",
    "move_type": "string (from move library)",
    "move_details": {},
    "outcome": "string (hit/miss/blocked/etc)"
  }
  ```
- Response: `{ "move_id": int, "status": "recorded", "session_id": int }`

### End Game Session
**PUT** `/session/<id>/end`
- Mark a game session as complete
- Body:
  ```json
  {
    "result": "win|loss|draw",
    "player_score": int,
    "opponent_score": int
  }
  ```
- Response: Session end confirmation with duration

---

## Move Library

### Get All Available Moves
**GET** `/moves`
- Retrieve all active moves in the game
- Query Parameters: None
- Response:
  ```json
  {
    "total_moves": int,
    "moves": [
      {
        "move_id": "string",
        "name": "string",
        "category": "offensive|defensive|special|utility",
        "description": "string",
        "base_damage": float,
        "accuracy": float (0-1),
        "speed": float,
        "energy_cost": float,
        "range_type": "melee|ranged|area"
      }
    ]
  }
  ```

### Get Move Details
**GET** `/moves/<move_id>`
- Get detailed information about a specific move
- Response:
  ```json
  {
    "move_id": "string",
    "name": "string",
    "category": "string",
    "description": "string",
    "base_damage": float,
    "cooldown_seconds": float,
    "energy_cost": float,
    "accuracy": float,
    "speed": float,
    "range_type": "string",
    "properties": {},
    "counter_moves": [list],
    "is_active": boolean
  }
  ```

### Get Moves by Category
**GET** `/moves/category/<category>`
- Get all moves in a specific category (offensive, defensive, special, utility)
- Response: List of moves filtered by category

### Create New Move
**POST** `/moves`
- Add a new move to the game library
- Body:
  ```json
  {
    "move_id": "string (unique)",
    "name": "string",
    "category": "offensive|defensive|special|utility",
    "description": "string",
    "base_damage": float,
    "cooldown_seconds": float,
    "energy_cost": float,
    "accuracy": float (0-1),
    "speed": float,
    "range_type": "melee|ranged|area",
    "properties": {},
    "counter_moves": [],
    "is_active": boolean
  }
  ```
- Response: `{ "status": "created", "move_id": "...", "name": "..." }`

### Update Move
**PUT** `/moves/<move_id>`
- Update an existing move
- Body: Any fields to update (same as create)
- Response: `{ "status": "updated", "move_id": "...", "name": "..." }`

### Delete Move
**DELETE** `/moves/<move_id>`
- Soft delete a move (marks as inactive)
- Response: `{ "status": "deleted", "move_id": "..." }`

### Validate Move
**POST** `/moves/validate`
- Check if a move exists and is valid
- Body: `{ "move_id": "string" }`
- Response: 
  ```json
  {
    "valid": boolean,
    "move_id": "string (if valid)",
    "name": "string (if valid)",
    "category": "string (if valid)"
  }
  ```

---

## Analytics

### Get Player Analytics
**GET** `/analytics/player/<player_id>`
- Get comprehensive statistics for a player
- Query Parameters:
  - `days`: int (default 30) - Analytics period
- Response:
  ```json
  {
    "player_id": "string",
    "period_days": int,
    "total_games": int,
    "wins": int,
    "losses": int,
    "draws": int,
    "win_rate": float,
    "average_score": float,
    "top_moves": [
      {
        "move": "string",
        "count": int
      }
    ]
  }
  ```

### Get Opponent Profile
**GET** `/analytics/opponent/<opponent_id>`
- Get opponent's playing patterns and tendencies
- Query Parameters:
  - `days`: int (default 30)
- Response:
  ```json
  {
    "opponent_id": "string",
    "total_moves": int,
    "move_distribution": { "move": count },
    "move_probabilities": { "move": probability },
    "favorite_move": "string",
    "winning_moves": { "move": count }
  }
  ```

---

## Predictions

### Predict Opponent's Next Move
**POST** `/predict/opponent-move/<opponent_id>`
- Predict the opponent's next move using ML
- Body: `{ "context": {} (optional) }`
- Response:
  ```json
  {
    "opponent_id": "string",
    "predicted_move": "string",
    "confidence": float (0-1),
    "alternatives": [
      {
        "move": "string",
        "probability": float
      }
    ],
    "timestamp": "..."
  }
  ```

---

## Strategies

### Get Optimized Strategy
**POST** `/strategies/optimize`
- Generate optimized strategy for a specific opponent matchup
- Body:
  ```json
  {
    "player_id": "string",
    "opponent_id": "string"
  }
  ```
- Response:
  ```json
  {
    "player_id": "string",
    "opponent_id": "string",
    "current_win_rate": float,
    "recommended_strategy": "string",
    "expected_improvement": float,
    "key_tactics": [strategies],
    "avoid_moves": [moves],
    "best_moves": [moves]
  }
  ```

### Get Improvement Suggestions
**POST** `/strategies/suggest`
- Get personalized improvement strategies
- Body:
  ```json
  {
    "player_id": "string",
    "current_win_rate": float
  }
  ```
- Response:
  ```json
  {
    "player_id": "string",
    "current_win_rate": float,
    "strategies": [
      {
        "name": "string",
        "description": "string",
        "actions": [],
        "expected_boost": float
      }
    ]
  }
  ```

---

## Default Moves

These moves are automatically created when the app starts:

### Offensive
- `attack` - Basic attack (15 dmg)
- `critical` - Critical strike (35 dmg, 70% accuracy)
- `skill` - Skill attack (20 dmg, ranged)
- `combo` - Combo chain (40 dmg)

### Defensive
- `defend` - Block incoming damage
- `dodge` - Evade attacks (75% accuracy)
- `counter` - Counter attack (25 dmg)

### Utility
- `charge` - Build up energy
- `heal` - Restore health

---

## Error Responses

### Common Errors

**400 Bad Request**
```json
{ "error": "Invalid request parameters" }
```

**404 Not Found**
```json
{ "error": "Resource not found" }
```

**500 Server Error**
```json
{ "error": "Internal server error" }
```

---

## Examples

### Record a Game and Moves
```bash
# 1. Create session
curl -X POST http://localhost:5000/api/session \
  -H "Content-Type: application/json" \
  -d '{
    "player_id": "player1",
    "opponent_id": "opponent1",
    "game_type": "ranked"
  }'

# 2. Record move
curl -X POST http://localhost:5000/api/session/1/move \
  -H "Content-Type: application/json" \
  -d '{
    "player_id": "player1",
    "move_type": "attack",
    "outcome": "hit"
  }'

# 3. End session
curl -X PUT http://localhost:5000/api/session/1/end \
  -H "Content-Type: application/json" \
  -d '{
    "result": "win",
    "player_score": 85,
    "opponent_score": 60
  }'
```

### Get Available Moves
```bash
curl http://localhost:5000/api/moves
```

### Predict Opponent Move
```bash
curl -X POST http://localhost:5000/api/predict/opponent-move/opponent1 \
  -H "Content-Type: application/json" \
  -d '{ "context": { "game_phase": "mid-game" } }'
```

---

## Rate Limiting

No rate limiting currently implemented. Can be added with Flask-Limiter if needed.

## CORS

CORS is enabled for all origins. Can be restricted to specific domains if needed.

