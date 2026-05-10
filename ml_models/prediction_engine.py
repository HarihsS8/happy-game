"""
Prediction Engine for opponent move prediction using ML
"""

import json
import random
from collections import defaultdict, Counter
from datetime import datetime, timedelta
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models import PlayerMove, GameSession


class PredictionEngine:
    """Predicts opponent's next moves using historical data and ML"""
    
    def __init__(self):
        self.move_sequence_memory = defaultdict(list)
        self.move_patterns = defaultdict(dict)
        self.confidence_threshold = 0.3
        
    def predict_next_move(self, player_id, context=None):
        """
        Predict the next move by a player
        
        Args:
            player_id: ID of the player
            context: Game context (position, time, etc.)
            
        Returns:
            dict with predicted move, confidence, and alternatives
        """
        context = context or {}
        
        # Get recent move history
        recent_moves = PlayerMove.query.filter_by(player_id=player_id).order_by(
            PlayerMove.timestamp.desc()
        ).limit(100).all()
        
        if not recent_moves:
            return {
                'move': 'random',
                'confidence': 0,
                'top_alternatives': []
            }
        
        # Build move sequence
        move_sequence = [m.move_type for m in reversed(recent_moves)]
        
        # Analyze patterns
        patterns = self._analyze_move_patterns(move_sequence)
        move_probabilities = self._calculate_move_probabilities(move_sequence)
        
        # Get context-based adjustments
        if context:
            contextual_probs = self._apply_context(move_probabilities, context)
        else:
            contextual_probs = move_probabilities
        
        # Get next move prediction
        if contextual_probs:
            predicted_move = max(contextual_probs, key=contextual_probs.get)
            confidence = contextual_probs[predicted_move]
            
            # Get top alternatives
            top_alts = sorted(
                contextual_probs.items(),
                key=lambda x: x[1],
                reverse=True
            )[:3]
        else:
            predicted_move = random.choice(move_sequence) if move_sequence else 'random'
            confidence = 0.3
            top_alts = []
        
        return {
            'move': predicted_move,
            'confidence': min(confidence, 1.0),
            'top_alternatives': [{'move': m[0], 'probability': m[1]} for m in top_alts]
        }
    
    def _analyze_move_patterns(self, move_sequence):
        """Analyze patterns in move sequences"""
        patterns = defaultdict(int)
        
        # Look for 2-move and 3-move sequences
        for i in range(len(move_sequence) - 2):
            pattern = f"{move_sequence[i]}->{move_sequence[i+1]}"
            patterns[pattern] += 1
        
        return patterns
    
    def _calculate_move_probabilities(self, move_sequence):
        """Calculate probability distribution of moves"""
        if not move_sequence:
            return {}
        
        # Count move frequencies
        move_counts = Counter(move_sequence)
        total = len(move_sequence)
        
        # Favor recent moves (decay factor)
        weighted_probs = {}
        for i, move in enumerate(move_sequence):
            weight = (i + 1) / total  # Recent moves weighted higher
            weighted_probs[move] = weighted_probs.get(move, 0) + weight
        
        # Normalize
        total_weight = sum(weighted_probs.values())
        if total_weight > 0:
            weighted_probs = {m: p / total_weight for m, p in weighted_probs.items()}
        
        return weighted_probs
    
    def _apply_context(self, move_probs, context):
        """Adjust probabilities based on game context"""
        adjusted = move_probs.copy()
        
        # Adjust based on game phase
        if context.get('game_phase') == 'endgame':
            # In endgame, players tend to be more aggressive
            for move in ['attack', 'critical']:
                if move in adjusted:
                    adjusted[move] *= 1.3
        
        # Adjust based on score
        if context.get('score_behind'):
            # Behind, tend to be more aggressive
            if 'attack' in adjusted:
                adjusted['attack'] *= 1.4
        
        # Normalize after adjustment
        total = sum(adjusted.values())
        if total > 0:
            adjusted = {m: p / total for m, p in adjusted.items()}
        
        return adjusted
    
    def predict_move_sequence(self, player_id, num_moves=5):
        """Predict the next N moves"""
        predictions = []
        for i in range(num_moves):
            pred = self.predict_next_move(player_id)
            predictions.append(pred['move'])
        
        return predictions
    
    def get_move_statistics(self, player_id, days=30):
        """Get move statistics for a player"""
        cutoff_date = datetime.now() - timedelta(days=days)
        
        moves = PlayerMove.query.filter(
            PlayerMove.player_id == player_id,
            PlayerMove.timestamp >= cutoff_date
        ).all()
        
        if not moves:
            return {}
        
        move_counts = Counter(m.move_type for m in moves)
        outcomes = Counter(m.outcome for m in moves)
        
        total_effectiveness = sum(m.effectiveness for m in moves)
        avg_effectiveness = total_effectiveness / len(moves) if moves else 0
        
        return {
            'total_moves': len(moves),
            'move_distribution': dict(move_counts),
            'outcome_distribution': dict(outcomes),
            'average_effectiveness': avg_effectiveness,
            'most_common_move': move_counts.most_common(1)[0] if move_counts else None
        }
    
    def calculate_move_effectiveness(self, move_type, outcomes):
        """Calculate effectiveness rating for a move type"""
        if not outcomes:
            return 0.5
        
        success_count = sum(1 for o in outcomes if o in ['hit', 'critical', 'win'])
        return success_count / len(outcomes) if outcomes else 0.5
    
    def update_predictions(self, player_id, new_move, move_outcome):
        """Update prediction model with new data"""
        # This would be called after each move to keep model updated
        pass
