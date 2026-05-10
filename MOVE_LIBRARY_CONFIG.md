# 🎮 Move Library Configuration Guide

## Overview

The Gaming Performance Analytics app includes a **Move Library System** that allows you to:
- Define all possible moves in your game
- Store move properties (damage, accuracy, cooldown, etc.)
- Validate moves during gameplay
- Track move performance metrics
- Customize the game for different playstyles

## Default Moves

The app comes with 8 pre-configured moves across 4 categories:

### Offensive Moves
1. **attack** - Basic attack (15 dmg, 95% acc)
2. **critical** - Powerful strike (35 dmg, 70% acc)
3. **skill** - Special skill (20 dmg, ranged)
4. **combo** - Multi-hit chain (40 dmg)

### Defensive Moves
5. **defend** - Block damage (0 dmg, fast)
6. **dodge** - Evade attacks (75% acc)
7. **counter** - Counterattack (25 dmg)

### Utility Moves
8. **charge** - Build energy
9. **heal** - Restore health (4s cooldown)

## Adding New Moves

### Via API (Recommended)

Use a REST client or curl:

```bash
curl -X POST http://localhost:5000/api/moves \
  -H "Content-Type: application/json" \
  -d '{
    "move_id": "earthquake",
    "name": "Earthquake",
    "category": "offensive",
    "description": "Massive ground shaking attack hitting all enemies",
    "base_damage": 45.0,
    "cooldown_seconds": 4.0,
    "energy_cost": 25.0,
    "accuracy": 1.0,
    "speed": 0.8,
    "range_type": "area",
    "counter_moves": ["dodge", "defend"],
    "properties": {"element": "earth", "aoe_radius": 20}
  }'
```

### Via Python Script

```python
import requests
import json

API_BASE = 'http://localhost:5000/api'

new_moves = [
    {
        "move_id": "fireblast",
        "name": "Fire Blast",
        "category": "offensive",
        "description": "Launch a blast of fire",
        "base_damage": 28.0,
        "cooldown_seconds": 2.0,
        "energy_cost": 12.0,
        "accuracy": 0.88,
        "speed": 1.0,
        "range_type": "ranged",
        "counter_moves": ["defend"],
        "properties": {"element": "fire", "burn_chance": 0.3}
    },
    {
        "move_id": "icefreeze",
        "name": "Ice Freeze",
        "category": "special",
        "description": "Freeze opponent in place",
        "base_damage": 15.0,
        "cooldown_seconds": 3.0,
        "energy_cost": 15.0,
        "accuracy": 0.75,
        "speed": 1.1,
        "range_type": "ranged",
        "counter_moves": ["counter"],
        "properties": {"element": "ice", "stun_duration": 2.0}
    }
]

for move in new_moves:
    response = requests.post(f'{API_BASE}/moves', json=move)
    print(f"Created: {response.json()}")
```

### Via Direct Database Insert

```python
from backend.app import app, db
from backend.models import GameMove
import json

with app.app_context():
    new_move = GameMove(
        move_id='lightning',
        name='Lightning Bolt',
        category='offensive',
        description='A bolt of electricity',
        base_damage=32.0,
        cooldown_seconds=2.5,
        energy_cost=14.0,
        accuracy=0.92,
        speed=1.1,
        range_type='ranged',
        counter_moves=json.dumps(['defend']),
        properties=json.dumps({'element': 'electric'})
    )
    db.session.add(new_move)
    db.session.commit()
    print(f"Created move: {new_move.name}")
```

## Move Properties Reference

### Basic Properties

| Property | Type | Example | Description |
|----------|------|---------|-------------|
| move_id | string | "attack" | Unique identifier |
| name | string | "Basic Attack" | Display name |
| category | string | "offensive" | Type category |
| description | string | "A basic melee attack" | What it does |

### Combat Properties

| Property | Type | Range | Description |
|----------|------|-------|-------------|
| base_damage | float | 0-100 | Damage inflicted |
| accuracy | float | 0.0-1.0 | Hit chance (0-100%) |
| cooldown_seconds | float | 0+ | Time to reuse |
| energy_cost | float | -50 to 50 | Energy consumed (-=gain) |

### Performance Properties

| Property | Type | Range | Description |
|----------|------|-------|-------------|
| speed | float | 0.1-5.0 | Execution speed (1.0=normal) |
| range_type | string | melee/ranged/area | Attack range |
| counter_moves | array | ["move1", "move2"] | Moves that counter this |

### Advanced Properties

| Property | Type | Description |
|----------|------|-------------|
| properties | object | Custom JSON for game logic |
| is_active | boolean | Whether move is available |

## Move Categories

### Offensive
- Used for attacking
- Have base_damage > 0
- Examples: attack, critical, skill, combo

### Defensive  
- Used for protection
- Have base_damage = 0
- Examples: defend, dodge, counter

### Special
- Mix of offensive and defensive
- Can have special effects
- Examples: counter, combo, freeze

### Utility
- Non-combat support moves
- Examples: charge, heal, recover

## Managing Moves

### List All Moves
```bash
curl http://localhost:5000/api/moves
```

### Get Specific Move
```bash
curl http://localhost:5000/api/moves/attack
```

### Get Moves by Category
```bash
curl http://localhost:5000/api/moves/category/offensive
```

### Update Move
```bash
curl -X PUT http://localhost:5000/api/moves/attack \
  -H "Content-Type: application/json" \
  -d '{
    "base_damage": 20.0,
    "accuracy": 0.97
  }'
```

### Deactivate Move
```bash
curl -X DELETE http://localhost:5000/api/moves/old_move
```

## Example: Creating a Game Move Set

Here's a complete example for creating a fantasy RPG move set:

```python
import requests

API = 'http://localhost:5000/api'

fantasy_moves = [
    # Basic Combat
    {
        "move_id": "slash",
        "name": "Slash",
        "category": "offensive",
        "description": "Basic sword slash",
        "base_damage": 12.0,
        "cooldown_seconds": 0.5,
        "energy_cost": 0,
        "accuracy": 1.0,
        "speed": 1.0,
        "range_type": "melee"
    },
    # Abilities
    {
        "move_id": "fireball",
        "name": "Fireball",
        "category": "offensive",
        "description": "Cast a fireball spell",
        "base_damage": 40.0,
        "cooldown_seconds": 3.0,
        "energy_cost": 15.0,
        "accuracy": 0.85,
        "speed": 0.9,
        "range_type": "ranged",
        "properties": {"element": "fire"}
    },
    # Defense
    {
        "move_id": "shield",
        "name": "Raise Shield",
        "category": "defensive",
        "description": "Raise shield for protection",
        "base_damage": 0,
        "cooldown_seconds": 0.5,
        "energy_cost": 5.0,
        "accuracy": 1.0,
        "speed": 0.5,
        "range_type": "melee"
    },
    # Healing
    {
        "move_id": "heal",
        "name": "Heal",
        "category": "utility",
        "description": "Restore health",
        "base_damage": 0,
        "cooldown_seconds": 5.0,
        "energy_cost": 20.0,
        "accuracy": 1.0,
        "speed": 0.3,
        "range_type": "area"
    }
]

for move in fantasy_moves:
    r = requests.post(f'{API}/moves', json=move)
    print(f"✓ {r.json()['name']}")
```

## Best Practices

### Balancing Moves
- **High damage moves**: Lower accuracy and higher cooldown
- **Low damage moves**: Higher accuracy and no cooldown
- **Utility moves**: Higher energy cost, no cooldown

### Counter System
- Define logical counters (dodge counters ranged attacks)
- Use for strategy recommendations
- Balance offense/defense options

### Energy Economics
- Positive cost = uses energy
- Negative cost = gains energy
- Total per-game energy should balance

### Speed Tuning
- 1.0 = normal speed
- < 1.0 = slower execution
- > 1.0 = faster execution

## Validation

Before using moves in production, validate them:

```python
import requests

API = 'http://localhost:5000/api'

# Submit for validation
response = requests.post(f'{API}/moves/validate', 
    json={'move_id': 'attack'})

result = response.json()
if result['valid']:
    print(f"✓ {result['name']} is valid")
else:
    print(f"✗ Move not found")
```

## Troubleshooting

### Move Not Appearing in Dashboard
- Check if `is_active` is True
- Verify move_id matches in database
- Clear browser cache and reload

### Can't Record Move
- Validate move exists: `GET /api/moves/validate`
- Check move is in active moves
- Restart backend if recently added

### API Errors
- 400: Check JSON syntax and required fields
- 404: Move doesn't exist
- 500: Check server logs

## Advanced: Custom Game Mechanics

Add custom properties for game-specific logic:

```python
new_move = {
    "move_id": "berserk",
    "name": "Berserk Mode",
    "category": "special",
    "description": "Enter berserk state",
    "base_damage": 0,
    "cooldown_seconds": 0,
    "energy_cost": 30,
    "accuracy": 1.0,
    "speed": 2.0,
    "range_type": "melee",
    "properties": {
        "buff": "increased_damage",
        "buff_amount": 1.5,
        "buff_duration": 5,
        "debuff": "reduced_defense",
        "debuff_amount": 0.7
    }
}
```

Your game can read the `properties` JSON and apply custom logic!

---

**Ready to customize? Start adding moves to your game! 🎮**
