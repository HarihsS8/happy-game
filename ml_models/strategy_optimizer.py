"""
Strategy Optimizer for generating optimal gameplay strategies
"""

import json
import sys
import os
from datetime import datetime, timedelta
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models import GameSession, PlayerMove, GameStrategy


class StrategyOptimizer:
    """Generates and optimizes strategies to maximize win rate"""
    
    def __init__(self):
        self.strategy_cache = {}
        self.move_win_rates = {}
        
    def optimize(self, player_id, opponent_id, current_win_rate):
        """
        Generate optimized strategy for a specific opponent matchup
        
        Args:
            player_id: Player ID
            opponent_id: Opponent ID  
            current_win_rate: Current win rate vs this opponent
            
        Returns:
            dict with optimized strategy
        """
        # Get head-to-head game history
        sessions = GameSession.query.filter(
            (GameSession.player_id == player_id) & 
            (GameSession.opponent_id == opponent_id)
        ).order_by(GameSession.started_at.desc()).limit(100).all()
        
        if not sessions:
            return self._default_strategy()
        
        # Analyze what works vs this opponent
        winning_moves = self._analyze_winning_moves(player_id, opponent_id, sessions)
        losing_moves = self._analyze_losing_moves(player_id, opponent_id, sessions)
        opponent_patterns = self._analyze_opponent_patterns(opponent_id)
        
        # Generate strategy
        strategy = {
            'strategy': self._generate_strategy_name(winning_moves),
            'expected_improvement': self._calculate_improvement(current_win_rate, winning_moves),
            'tactics': self._generate_tactics(winning_moves, opponent_patterns),
            'avoid': list(losing_moves.keys())[:5],
            'best_moves': list(winning_moves.keys())[:5]
        }
        
        return strategy
    
    def suggest_improvements(self, player_id, current_win_rate):
        """Generate list of strategies to improve win rate"""
        strategies = []
        
        # Get recent games
        recent_sessions = GameSession.query.filter(
            GameSession.player_id == player_id
        ).order_by(GameSession.started_at.desc()).limit(50).all()
        
        if not recent_sessions:
            return self._default_suggestions()
        
        # Analyze current performance
        move_stats = self._analyze_move_effectiveness(player_id)
        playstyle = self._determine_playstyle(player_id)
        weak_areas = self._identify_weak_areas(player_id)
        
        # Generate improvement suggestions
        if current_win_rate < 0.4:
            strategies.append({
                'name': 'Fundamental Improvement',
                'description': 'Focus on mastering basic moves',
                'actions': [
                    'Improve move accuracy with basic attacks',
                    'Practice defensive positioning',
                    'Work on timing'
                ],
                'expected_boost': 0.15
            })
        
        if playstyle == 'aggressive':
            strategies.append({
                'name': 'Balanced Aggression',
                'description': 'Add more defensive elements to your aggressive play',
                'actions': [
                    'Mix in 30% defensive moves',
                    'Learn block/parry techniques',
                    'Improve position management'
                ],
                'expected_boost': 0.10
            })
        
        if playstyle == 'defensive':
            strategies.append({
                'name': 'Aggressive Counter',
                'description': 'Convert defense into offense',
                'actions': [
                    'Practice counter attacks',
                    'Learn to punish opponent mistakes',
                    'Add offensive skills to your rotation'
                ],
                'expected_boost': 0.12
            })
        
        # Add weakness-specific strategies
        for weakness in weak_areas:
            strategies.append({
                'name': f'Master {weakness.title()}',
                'description': f'Improve performance in {weakness}',
                'actions': [
                    f'Practice {weakness} scenarios',
                    f'Study expert {weakness} techniques',
                    f'Play against opponents strong in {weakness}'
                ],
                'expected_boost': 0.08
            })
        
        return strategies
    
    def _analyze_winning_moves(self, player_id, opponent_id, sessions):
        """Analyze which moves lead to wins"""
        winning_moves = {}
        
        for session in sessions:
            if session.result != 'win':
                continue
            
            moves = PlayerMove.query.filter_by(
                session_id=session.id,
                player_id=player_id
            ).all()
            
            for move in moves:
                if move.outcome in ['hit', 'critical', 'win']:
                    winning_moves[move.move_type] = winning_moves.get(move.move_type, 0) + 1
        
        return Counter(winning_moves)
    
    def _analyze_losing_moves(self, player_id, opponent_id, sessions):
        """Analyze which moves lead to losses"""
        losing_moves = {}
        
        for session in sessions:
            if session.result != 'loss':
                continue
            
            moves = PlayerMove.query.filter_by(
                session_id=session.id,
                player_id=player_id
            ).all()
            
            for move in moves:
                if move.outcome in ['miss', 'blocked', 'loss']:
                    losing_moves[move.move_type] = losing_moves.get(move.move_type, 0) + 1
        
        return Counter(losing_moves)
    
    def _analyze_opponent_patterns(self, opponent_id):
        """Analyze opponent's play patterns"""
        moves = PlayerMove.query.filter_by(player_id=opponent_id).order_by(
            PlayerMove.timestamp.desc()
        ).limit(200).all()
        
        if not moves:
            return {}
        
        move_counts = Counter(m.move_type for m in moves)
        
        # Identify patterns (what opponent does after specific moves)
        patterns = {}
        for i in range(len(moves) - 1):
            prev_move = moves[i+1].move_type
            next_move = moves[i].move_type
            
            key = f"{prev_move}->{next_move}"
            patterns[key] = patterns.get(key, 0) + 1
        
        return {
            'favorite_moves': move_counts.most_common(3),
            'patterns': patterns
        }
    
    def _generate_strategy_name(self, winning_moves):
        """Generate a descriptive strategy name"""
        if not winning_moves:
            return 'Balanced Approach'
        
        top_move = winning_moves.most_common(1)[0][0]
        
        strategies = {
            'attack': 'Aggressive Assault',
            'defend': 'Rock Solid Defense',
            'skill': 'Tactical Mastery',
            'dodge': 'Evasion Tactics',
            'counter': 'Counter Intelligence',
            'combo': 'Combo Chains'
        }
        
        return strategies.get(top_move, 'Optimized Strategy')
    
    def _calculate_improvement(self, current_rate, winning_moves):
        """Calculate expected improvement from playing optimized strategy"""
        if not winning_moves:
            return 0.05
        
        # Base improvement + bonus based on dominated moves
        base_improvement = 0.10
        win_bonus = len(winning_moves) * 0.02
        
        return min(base_improvement + win_bonus, 0.30)
    
    def _generate_tactics(self, winning_moves, opponent_patterns):
        """Generate specific tactical recommendations"""
        tactics = []
        
        if winning_moves:
            top_3_moves = winning_moves.most_common(3)
            for move, count in top_3_moves:
                tactics.append(f"Use '{move}' liberally - highly effective against this opponent")
        
        # Counter opponent's favorite moves
        if opponent_patterns and 'favorite_moves' in opponent_patterns:
            for opp_move, _ in opponent_patterns['favorite_moves'][:2]:
                tactics.append(f"Practice countering '{opp_move}' - opponent's favorite")
        
        tactics.extend([
            'Alternate moves to prevent predictability',
            'Watch for opponent patterns and adapt',
            'Punish opponent mistakes immediately'
        ])
        
        return tactics[:5]
    
    def _determine_playstyle(self, player_id):
        """Determine player's natural playstyle"""
        moves = PlayerMove.query.filter_by(player_id=player_id).order_by(
            PlayerMove.timestamp.desc()
        ).limit(100).all()
        
        if not moves:
            return 'balanced'
        
        move_counts = Counter(m.move_type for m in moves)
        
        aggressive_moves = sum(count for move, count in move_counts.items() if move in ['attack', 'critical'])
        defensive_moves = sum(count for move, count in move_counts.items() if move in ['defend', 'dodge'])
        
        total = sum(move_counts.values())
        
        if total == 0:
            return 'balanced'
        
        agg_ratio = aggressive_moves / total
        def_ratio = defensive_moves / total
        
        if agg_ratio > 0.55:
            return 'aggressive'
        elif def_ratio > 0.55:
            return 'defensive'
        else:
            return 'balanced'
    
    def _analyze_move_effectiveness(self, player_id):
        """Analyze effectiveness of player's moves"""
        moves = PlayerMove.query.filter_by(player_id=player_id).all()
        
        effectiveness = {}
        for move in moves:
            if move.move_type not in effectiveness:
                effectiveness[move.move_type] = []
            effectiveness[move.move_type].append(move.effectiveness)
        
        return {move: sum(scores) / len(scores) for move, scores in effectiveness.items()}
    
    def _identify_weak_areas(self, player_id):
        """Identify areas where player is weak"""
        move_effectiveness = self._analyze_move_effectiveness(player_id)
        
        weak_areas = []
        if move_effectiveness:
            avg_effectiveness = sum(move_effectiveness.values()) / len(move_effectiveness)
            
            for move, effectiveness in move_effectiveness.items():
                if effectiveness < avg_effectiveness * 0.7:
                    weak_areas.append(move)
        
        return weak_areas[:3]
    
    def _default_strategy(self):
        """Return default strategy for new matchups"""
        return {
            'strategy': 'Balanced Approach',
            'expected_improvement': 0.10,
            'tactics': [
                'Start with defensive playing',
                'Learn opponent patterns',
                'Gradually increase aggression',
                'Mix moves to stay unpredictable'
            ],
            'avoid': []
        }
    
    def _default_suggestions(self):
        """Return default improvement suggestions"""
        return [
            {
                'name': 'Build Game Experience',
                'description': 'Play more games to gather data',
                'actions': ['Play at least 10 games', 'Record all moves', 'Analyze patterns'],
                'expected_boost': 0.15
            },
            {
                'name': 'Master Fundamentals',
                'description': 'Focus on basic moves and positioning',
                'actions': ['Practice attack moves', 'Learn defensive positioning', 'Improve timing'],
                'expected_boost': 0.15
            }
        ]
