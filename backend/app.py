"""
Gaming Performance Analytics & Prediction System
Main Flask API server for collecting gamer data and predicting opponent moves
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import json
import os
import sys

# Add parent directories to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models import db, GameSession, PlayerMove, OpponentProfile, GameStrategy, GameMove
from ml_models.prediction_engine import PredictionEngine
from ml_models.strategy_optimizer import StrategyOptimizer

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///gaming_analytics.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize ML engines
prediction_engine = PredictionEngine()
strategy_optimizer = StrategyOptimizer()

# Initialize database and default moves
def init_default_moves():
    """Initialize default moves in the database"""
    with app.app_context():
        db.create_all()
        
        # Create default moves if they don't exist
        if GameMove.query.count() == 0:
            default_moves = [
                # Offensive moves
                GameMove(
                    move_id='attack',
                    name='Basic Attack',
                    category='offensive',
                    description='A basic melee attack dealing standard damage',
                    base_damage=15.0,
                    cooldown_seconds=0.5,
                    energy_cost=5.0,
                    accuracy=0.95,
                    speed=1.0,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'dodge'])
                ),
                GameMove(
                    move_id='critical',
                    name='Critical Strike',
                    category='offensive',
                    description='A powerful blow with increased damage but lower accuracy',
                    base_damage=35.0,
                    cooldown_seconds=3.0,
                    energy_cost=15.0,
                    accuracy=0.70,
                    speed=1.5,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'counter'])
                ),
                GameMove(
                    move_id='skill',
                    name='Skill Attack',
                    category='offensive',
                    description='A special skill-based attack with varied effects',
                    base_damage=20.0,
                    cooldown_seconds=2.0,
                    energy_cost=10.0,
                    accuracy=0.85,
                    speed=0.8,
                    range_type='ranged',
                    counter_moves=json.dumps(['dodge'])
                ),
                GameMove(
                    move_id='combo',
                    name='Combo Chain',
                    category='offensive',
                    description='A sequence of rapid strikes',
                    base_damage=40.0,
                    cooldown_seconds=5.0,
                    energy_cost=20.0,
                    accuracy=0.80,
                    speed=1.2,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'dodge', 'counter'])
                ),
                # Defensive moves
                GameMove(
                    move_id='defend',
                    name='Defend',
                    category='defensive',
                    description='Reduce incoming damage by blocking',
                    base_damage=0.0,
                    cooldown_seconds=0.3,
                    energy_cost=3.0,
                    accuracy=1.0,
                    speed=0.5,
                    range_type='melee',
                    counter_moves=json.dumps(['critical', 'combo'])
                ),
                GameMove(
                    move_id='dodge',
                    name='Dodge',
                    category='defensive',
                    description='Evade incoming attacks',
                    base_damage=0.0,
                    cooldown_seconds=1.0,
                    energy_cost=5.0,
                    accuracy=0.75,
                    speed=0.6,
                    range_type='area',
                    counter_moves=json.dumps(['attack', 'skill'])
                ),
                GameMove(
                    move_id='counter',
                    name='Counter Attack',
                    category='offensive',
                    description='Block and immediately counterattack',
                    base_damage=25.0,
                    cooldown_seconds=2.0,
                    energy_cost=8.0,
                    accuracy=0.80,
                    speed=1.1,
                    range_type='melee',
                    counter_moves=json.dumps(['attack'])
                ),
                # Utility moves
                GameMove(
                    move_id='charge',
                    name='Charge',
                    category='utility',
                    description='Build up energy for a stronger next attack',
                    base_damage=0.0,
                    cooldown_seconds=0.0,
                    energy_cost=-10.0,  # Gains energy
                    accuracy=1.0,
                    speed=0.5,
                    range_type='melee',
                    counter_moves=json.dumps([])
                ),
                GameMove(
                    move_id='heal',
                    name='Heal',
                    category='utility',
                    description='Restore health during combat',
                    base_damage=0.0,
                    cooldown_seconds=4.0,
                    energy_cost=15.0,
                    accuracy=1.0,
                    speed=0.3,
                    range_type='area',
                    counter_moves=json.dumps(['attack', 'skill'])
                ),
            ]
            
            for move in default_moves:
                db.session.add(move)
            
            db.session.commit()

# Initialize on app creation
init_default_moves()

# ==================== Database Routes ====================

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()}), 200


@app.route('/api/session', methods=['POST'])
def create_game_session():
    """Create a new game session"""
    try:
        data = request.json
        session = GameSession(
            player_id=data.get('player_id'),
            opponent_id=data.get('opponent_id'),
            game_type=data.get('game_type', 'default'),
            started_at=datetime.now(),
            session_metadata=json.dumps(data.get('metadata', {}))
        )
        db.session.add(session)
        db.session.commit()
        
        return jsonify({
            "session_id": session.id,
            "status": "created",
            "created_at": session.started_at.isoformat()
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/session/<int:session_id>/move', methods=['POST'])
def record_move(session_id):
    """Record a player's move in a session"""
    try:
        data = request.json
        move = PlayerMove(
            session_id=session_id,
            player_id=data.get('player_id'),
            move_type=data.get('move_type'),
            move_details=json.dumps(data.get('move_details', {})),
            timestamp=datetime.now(),
            outcome=data.get('outcome', 'pending')
        )
        db.session.add(move)
        db.session.commit()
        
        return jsonify({
            "move_id": move.id,
            "status": "recorded",
            "session_id": session_id
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/session/<int:session_id>/end', methods=['PUT'])
def end_game_session(session_id):
    """End a game session and record results"""
    try:
        data = request.json
        session = GameSession.query.get(session_id)
        
        if not session:
            return jsonify({"error": "Session not found"}), 404
        
        session.ended_at = datetime.now()
        session.result = data.get('result', 'draw')  # 'win', 'loss', 'draw'
        session.player_score = data.get('player_score', 0)
        session.opponent_score = data.get('opponent_score', 0)
        
        db.session.commit()
        
        return jsonify({
            "session_id": session_id,
            "status": "ended",
            "result": session.result,
            "duration": (session.ended_at - session.started_at).total_seconds()
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ==================== Prediction Routes ====================

@app.route('/api/predict/opponent-move/<int:opponent_id>', methods=['POST'])
def predict_opponent_move(opponent_id):
    """Predict opponent's next move based on historical data"""
    try:
        data = request.json
        context = data.get('context', {})
        
        # Get opponent's move history
        moves = PlayerMove.query.filter_by(player_id=opponent_id).all()
        
        if len(moves) < 5:
            return jsonify({
                "prediction": "insufficient_data",
                "confidence": 0,
                "message": "Need at least 5 moves to make predictions"
            }), 200
        
        # Use prediction engine
        prediction = prediction_engine.predict_next_move(opponent_id, context)
        
        return jsonify({
            "opponent_id": opponent_id,
            "predicted_move": prediction['move'],
            "confidence": prediction['confidence'],
            "alternatives": prediction['top_alternatives'],
            "timestamp": datetime.now().isoformat()
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/strategies/optimize', methods=['POST'])
def get_optimized_strategy():
    """Get optimized move strategy based on opponent profile and win rate"""
    try:
        data = request.json
        player_id = data.get('player_id')
        opponent_id = data.get('opponent_id')
        
        # Get player's recent performance
        sessions = GameSession.query.filter_by(
            player_id=player_id,
            opponent_id=opponent_id
        ).order_by(GameSession.started_at.desc()).limit(50).all()
        
        if not sessions:
            return jsonify({
                "error": "No game history found",
                "recommendation": "Play more games to build strategy"
            }), 200
        
        # Calculate win rate
        wins = sum(1 for s in sessions if s.result == 'win')
        win_rate = wins / len(sessions) if sessions else 0
        
        # Get optimized strategy
        strategy = strategy_optimizer.optimize(player_id, opponent_id, win_rate)
        
        return jsonify({
            "player_id": player_id,
            "opponent_id": opponent_id,
            "current_win_rate": win_rate,
            "recommended_strategy": strategy['strategy'],
            "expected_improvement": strategy['expected_improvement'],
            "key_tactics": strategy['tactics'],
            "avoid_moves": strategy['avoid']
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ==================== Analytics Routes ====================

@app.route('/api/analytics/player/<int:player_id>', methods=['GET'])
def get_player_analytics(player_id):
    """Get comprehensive analytics for a player"""
    try:
        days = request.args.get('days', 30, type=int)
        cutoff_date = datetime.now() - timedelta(days=days)
        
        sessions = GameSession.query.filter(
            GameSession.player_id == player_id,
            GameSession.started_at >= cutoff_date
        ).all()
        
        if not sessions:
            return jsonify({"message": "No data found"}), 200
        
        total_games = len(sessions)
        wins = sum(1 for s in sessions if s.result == 'win')
        losses = sum(1 for s in sessions if s.result == 'loss')
        draws = sum(1 for s in sessions if s.result == 'draw')
        avg_score = sum(s.player_score or 0 for s in sessions) / total_games
        
        # Get most used moves
        moves = PlayerMove.query.filter(
            PlayerMove.player_id == player_id,
            PlayerMove.timestamp >= cutoff_date
        ).all()
        
        move_counts = {}
        for move in moves:
            move_counts[move.move_type] = move_counts.get(move.move_type, 0) + 1
        
        top_moves = sorted(move_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        return jsonify({
            "player_id": player_id,
            "period_days": days,
            "total_games": total_games,
            "wins": wins,
            "losses": losses,
            "draws": draws,
            "win_rate": wins / total_games if total_games > 0 else 0,
            "average_score": avg_score,
            "top_moves": [{"move": m[0], "count": m[1]} for m in top_moves]
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/analytics/opponent/<int:opponent_id>', methods=['GET'])
def get_opponent_profile(opponent_id):
    """Get opponent profile and tendencies"""
    try:
        days = request.args.get('days', 30, type=int)
        cutoff_date = datetime.now() - timedelta(days=days)
        
        moves = PlayerMove.query.filter(
            PlayerMove.player_id == opponent_id,
            PlayerMove.timestamp >= cutoff_date
        ).all()
        
        if not moves:
            return jsonify({"message": "No opponent data found"}), 200
        
        move_counts = {}
        winning_moves = {}
        
        for move in moves:
            move_counts[move.move_type] = move_counts.get(move.move_type, 0) + 1
            if move.outcome == 'win':
                winning_moves[move.move_type] = winning_moves.get(move.move_type, 0) + 1
        
        # Calculate move probabilities
        move_probabilities = {
            move: count / len(moves) 
            for move, count in move_counts.items()
        }
        
        return jsonify({
            "opponent_id": opponent_id,
            "total_moves": len(moves),
            "move_distribution": move_counts,
            "move_probabilities": move_probabilities,
            "favorite_move": max(move_counts, key=move_counts.get) if move_counts else None,
            "winning_moves": winning_moves
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ==================== Strategy Routes ====================

@app.route('/api/strategies/suggest', methods=['POST'])
def suggest_strategy():
    """Suggest strategies to increase win rate"""
    try:
        data = request.json
        player_id = data.get('player_id')
        current_win_rate = data.get('current_win_rate', 0)
        
        strategies = strategy_optimizer.suggest_improvements(player_id, current_win_rate)
        
        return jsonify({
            "player_id": player_id,
            "current_win_rate": current_win_rate,
            "strategies": strategies
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ==================== Move Library Routes ====================

@app.route('/api/moves', methods=['GET'])
def get_all_moves():
    """Get all available moves in the game"""
    try:
        moves = GameMove.query.filter_by(is_active=True).all()
        
        return jsonify({
            "total_moves": len(moves),
            "moves": [{
                "move_id": m.move_id,
                "name": m.name,
                "category": m.category,
                "description": m.description,
                "base_damage": m.base_damage,
                "accuracy": m.accuracy,
                "speed": m.speed,
                "energy_cost": m.energy_cost,
                "range_type": m.range_type
            } for m in moves]
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves/<move_id>', methods=['GET'])
def get_move_details(move_id):
    """Get detailed information about a specific move"""
    try:
        move = GameMove.query.filter_by(move_id=move_id).first()
        
        if not move:
            return jsonify({"error": "Move not found"}), 404
        
        return jsonify({
            "move_id": move.move_id,
            "name": move.name,
            "category": move.category,
            "description": move.description,
            "base_damage": move.base_damage,
            "cooldown_seconds": move.cooldown_seconds,
            "energy_cost": move.energy_cost,
            "accuracy": move.accuracy,
            "speed": move.speed,
            "range_type": move.range_type,
            "properties": json.loads(move.properties) if move.properties else {},
            "counter_moves": json.loads(move.counter_moves) if move.counter_moves else [],
            "is_active": move.is_active
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves', methods=['POST'])
def create_move():
    """Create a new game move"""
    try:
        data = request.json
        
        # Check if move already exists
        existing = GameMove.query.filter_by(move_id=data.get('move_id')).first()
        if existing:
            return jsonify({"error": "Move already exists"}), 400
        
        move = GameMove(
            move_id=data.get('move_id'),
            name=data.get('name'),
            category=data.get('category', 'utility'),
            description=data.get('description'),
            base_damage=data.get('base_damage', 10.0),
            cooldown_seconds=data.get('cooldown_seconds', 0.0),
            energy_cost=data.get('energy_cost', 0.0),
            accuracy=data.get('accuracy', 1.0),
            speed=data.get('speed', 1.0),
            range_type=data.get('range_type', 'melee'),
            properties=json.dumps(data.get('properties', {})),
            counter_moves=json.dumps(data.get('counter_moves', [])),
            is_active=data.get('is_active', True)
        )
        
        db.session.add(move)
        db.session.commit()
        
        return jsonify({
            "status": "created",
            "move_id": move.move_id,
            "name": move.name
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves/<move_id>', methods=['PUT'])
def update_move(move_id):
    """Update an existing game move"""
    try:
        move = GameMove.query.filter_by(move_id=move_id).first()
        
        if not move:
            return jsonify({"error": "Move not found"}), 404
        
        data = request.json
        
        # Update fields
        if 'name' in data:
            move.name = data['name']
        if 'category' in data:
            move.category = data['category']
        if 'description' in data:
            move.description = data['description']
        if 'base_damage' in data:
            move.base_damage = data['base_damage']
        if 'cooldown_seconds' in data:
            move.cooldown_seconds = data['cooldown_seconds']
        if 'energy_cost' in data:
            move.energy_cost = data['energy_cost']
        if 'accuracy' in data:
            move.accuracy = data['accuracy']
        if 'speed' in data:
            move.speed = data['speed']
        if 'range_type' in data:
            move.range_type = data['range_type']
        if 'properties' in data:
            move.properties = json.dumps(data['properties'])
        if 'counter_moves' in data:
            move.counter_moves = json.dumps(data['counter_moves'])
        if 'is_active' in data:
            move.is_active = data['is_active']
        
        move.updated_at = datetime.now()
        db.session.commit()
        
        return jsonify({
            "status": "updated",
            "move_id": move.move_id,
            "name": move.name
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves/<move_id>', methods=['DELETE'])
def delete_move(move_id):
    """Delete a game move (soft delete - mark as inactive)"""
    try:
        move = GameMove.query.filter_by(move_id=move_id).first()
        
        if not move:
            return jsonify({"error": "Move not found"}), 404
        
        move.is_active = False
        move.updated_at = datetime.now()
        db.session.commit()
        
        return jsonify({
            "status": "deleted",
            "move_id": move_id
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves/category/<category>', methods=['GET'])
def get_moves_by_category(category):
    """Get all moves in a specific category"""
    try:
        moves = GameMove.query.filter_by(category=category, is_active=True).all()
        
        return jsonify({
            "category": category,
            "total_moves": len(moves),
            "moves": [{
                "move_id": m.move_id,
                "name": m.name,
                "base_damage": m.base_damage,
                "accuracy": m.accuracy,
                "speed": m.speed
            } for m in moves]
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/api/moves/validate', methods=['POST'])
def validate_move():
    """Validate if a move is valid/exists in the game"""
    try:
        data = request.json
        move_id = data.get('move_id')
        
        move = GameMove.query.filter_by(move_id=move_id, is_active=True).first()
        
        if not move:
            return jsonify({
                "valid": False,
                "message": "Move not found or inactive"
            }), 200
        
        return jsonify({
            "valid": True,
            "move_id": move.move_id,
            "name": move.name,
            "category": move.category
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ==================== Initialization ====================

@app.before_request
def init_db():
    """Initialize database tables and default moves"""
    with app.app_context():
        db.create_all()
        
        # Create default moves if they don't exist
        if GameMove.query.count() == 0:
            default_moves = [
                # Offensive moves
                GameMove(
                    move_id='attack',
                    name='Basic Attack',
                    category='offensive',
                    description='A basic melee attack dealing standard damage',
                    base_damage=15.0,
                    cooldown_seconds=0.5,
                    energy_cost=5.0,
                    accuracy=0.95,
                    speed=1.0,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'dodge'])
                ),
                GameMove(
                    move_id='critical',
                    name='Critical Strike',
                    category='offensive',
                    description='A powerful blow with increased damage but lower accuracy',
                    base_damage=35.0,
                    cooldown_seconds=3.0,
                    energy_cost=15.0,
                    accuracy=0.70,
                    speed=1.5,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'counter'])
                ),
                GameMove(
                    move_id='skill',
                    name='Skill Attack',
                    category='special',
                    description='A special skill-based attack with varied effects',
                    base_damage=20.0,
                    cooldown_seconds=2.0,
                    energy_cost=10.0,
                    accuracy=0.85,
                    speed=0.8,
                    range_type='ranged',
                    counter_moves=json.dumps(['dodge'])
                ),
                GameMove(
                    move_id='combo',
                    name='Combo Chain',
                    category='offensive',
                    description='A sequence of rapid strikes',
                    base_damage=40.0,
                    cooldown_seconds=5.0,
                    energy_cost=20.0,
                    accuracy=0.80,
                    speed=1.2,
                    range_type='melee',
                    counter_moves=json.dumps(['defend', 'dodge', 'counter'])
                ),
                # Defensive moves
                GameMove(
                    move_id='defend',
                    name='Defend',
                    category='defensive',
                    description='Reduce incoming damage by blocking',
                    base_damage=0.0,
                    cooldown_seconds=0.3,
                    energy_cost=3.0,
                    accuracy=1.0,
                    speed=0.5,
                    range_type='melee',
                    counter_moves=json.dumps(['critical', 'combo'])
                ),
                GameMove(
                    move_id='dodge',
                    name='Dodge',
                    category='defensive',
                    description='Evade incoming attacks',
                    base_damage=0.0,
                    cooldown_seconds=1.0,
                    energy_cost=5.0,
                    accuracy=0.75,
                    speed=0.6,
                    range_type='area',
                    counter_moves=json.dumps(['attack', 'skill'])
                ),
                GameMove(
                    move_id='counter',
                    name='Counter Attack',
                    category='offensive',
                    description='Block and immediately counterattack',
                    base_damage=25.0,
                    cooldown_seconds=2.0,
                    energy_cost=8.0,
                    accuracy=0.80,
                    speed=1.1,
                    range_type='melee',
                    counter_moves=json.dumps(['attack'])
                ),
                # Utility moves
                GameMove(
                    move_id='charge',
                    name='Charge',
                    category='utility',
                    description='Build up energy for a stronger next attack',
                    base_damage=0.0,
                    cooldown_seconds=0.0,
                    energy_cost=-10.0,  # Gains energy
                    accuracy=1.0,
                    speed=0.5,
                    range_type='melee',
                    counter_moves=json.dumps([])
                ),
                GameMove(
                    move_id='heal',
                    name='Heal',
                    category='utility',
                    description='Restore health during combat',
                    base_damage=0.0,
                    cooldown_seconds=4.0,
                    energy_cost=15.0,
                    accuracy=1.0,
                    speed=0.3,
                    range_type='area',
                    counter_moves=json.dumps(['attack', 'skill'])
                ),
            ]
            
            for move in default_moves:
                db.session.add(move)
            
            db.session.commit()
            print("✅ Default game moves initialized")


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
