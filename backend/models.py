"""
Database models for gaming analytics system
"""

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy.dialects.sqlite import JSON

db = SQLAlchemy()


class GameSession(db.Model):
    """Stores gaming sessions"""
    __tablename__ = 'game_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.String(100), nullable=False, index=True)
    opponent_id = db.Column(db.String(100), nullable=False, index=True)
    game_type = db.Column(db.String(50), default='default')
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    ended_at = db.Column(db.DateTime)
    result = db.Column(db.String(20))  # 'win', 'loss', 'draw'
    player_score = db.Column(db.Integer, default=0)
    opponent_score = db.Column(db.Integer, default=0)
    session_metadata = db.Column(db.Text)  # JSON metadata
    
    moves = db.relationship('PlayerMove', backref='session', lazy=True)
    
    def __repr__(self):
        return f'<GameSession {self.id}: {self.player_id} vs {self.opponent_id}>'


class PlayerMove(db.Model):
    """Stores individual moves made by players"""
    __tablename__ = 'player_moves'
    
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('game_sessions.id'), nullable=False, index=True)
    player_id = db.Column(db.String(100), nullable=False, index=True)
    move_type = db.Column(db.String(100), nullable=False)  # attack, defend, skill, etc.
    move_details = db.Column(db.Text)  # JSON with move parameters
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.now)
    outcome = db.Column(db.String(20), default='pending')  # 'hit', 'miss', 'blocked', 'critical', etc.
    effectiveness = db.Column(db.Float, default=0.5)  # 0-1 scale
    
    def __repr__(self):
        return f'<PlayerMove {self.id}: {self.player_id} - {self.move_type}>'


class OpponentProfile(db.Model):
    """Stores opponent profiles and playing patterns"""
    __tablename__ = 'opponent_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    opponent_id = db.Column(db.String(100), unique=True, index=True, nullable=False)
    skill_level = db.Column(db.String(50))  # 'novice', 'intermediate', 'expert'
    favorite_moves = db.Column(db.Text)  # JSON list of most used moves
    win_rate_vs_user = db.Column(db.Float, default=0.5)
    total_games_vs_user = db.Column(db.Integer, default=0)
    last_played = db.Column(db.DateTime)
    move_patterns = db.Column(db.Text)  # JSON with move frequencies
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    def __repr__(self):
        return f'<OpponentProfile {self.opponent_id}>'


class GameStrategy(db.Model):
    """Stores recommended strategies for beating specific opponents"""
    __tablename__ = 'game_strategies'
    
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.String(100), nullable=False, index=True)
    opponent_id = db.Column(db.String(100), nullable=False, index=True)
    strategy_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    recommended_moves = db.Column(db.Text)  # JSON list of moves
    avoid_moves = db.Column(db.Text)  # JSON list of moves to avoid
    expected_win_rate = db.Column(db.Float, default=0.5)
    effectiveness_score = db.Column(db.Float, default=0.5)  # Based on actual results
    times_used = db.Column(db.Integer, default=0)
    times_won = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    def __repr__(self):
        return f'<GameStrategy {self.id}: {self.player_id} vs {self.opponent_id}>'


class PlayerProfile(db.Model):
    """Stores player profiles and statistics"""
    __tablename__ = 'player_profiles'
    
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.String(100), unique=True, nullable=False, index=True)
    username = db.Column(db.String(100))
    skill_level = db.Column(db.String(50))  # 'novice', 'intermediate', 'expert'
    total_games = db.Column(db.Integer, default=0)
    total_wins = db.Column(db.Integer, default=0)
    overall_win_rate = db.Column(db.Float, default=0.5)
    elo_rating = db.Column(db.Float, default=1200.0)
    preferred_playstyle = db.Column(db.String(100))  # 'aggressive', 'defensive', 'balanced'
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    def __repr__(self):
        return f'<PlayerProfile {self.player_id}>'


class GameMove(db.Model):
    """Stores all possible moves available in the game"""
    __tablename__ = 'game_moves'
    
    id = db.Column(db.Integer, primary_key=True)
    move_id = db.Column(db.String(100), unique=True, nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'offensive', 'defensive', 'utility', 'special'
    description = db.Column(db.Text)
    base_damage = db.Column(db.Float, default=10.0)
    cooldown_seconds = db.Column(db.Float, default=0.0)
    energy_cost = db.Column(db.Float, default=0.0)
    accuracy = db.Column(db.Float, default=1.0)  # 0-1 scale
    speed = db.Column(db.Float, default=1.0)  # Execution speed (1.0 = normal)
    range_type = db.Column(db.String(50), default='melee')  # 'melee', 'ranged', 'area'
    properties = db.Column(db.Text)  # JSON with additional properties
    counter_moves = db.Column(db.Text)  # JSON list of moves that counter this
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    def __repr__(self):
        return f'<GameMove {self.move_id}: {self.name}>'
