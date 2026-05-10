"""
Data generator for testing the gaming analytics system
Generates sample game sessions and moves for demonstration
"""

import sys
import os
import json
from datetime import datetime, timedelta
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app import app, db
from backend.models import GameSession, PlayerMove, OpponentProfile


def generate_sample_data():
    """Generate sample gaming data for demonstration"""
    
    with app.app_context():
        db.create_all()
        
        player_id = "player_demo_001"
        opponent_id = "opponent_demo_001"
        
        # Move types and outcomes
        move_types = ['attack', 'defend', 'skill', 'dodge', 'counter', 'combo']
        outcomes = ['hit', 'miss', 'blocked', 'critical', 'win', 'loss']
        
        print("📊 Generating sample gaming data...")
        
        # Generate 20 game sessions
        for game_num in range(20):
            started_at = datetime.now() - timedelta(days=30 - game_num)
            
            session = GameSession(
                player_id=player_id,
                opponent_id=opponent_id,
                game_type='ranked',
                started_at=started_at,
                ended_at=started_at + timedelta(minutes=random.randint(5, 30)),
                result=random.choice(['win', 'loss', 'draw']),
                player_score=random.randint(20, 100),
                opponent_score=random.randint(20, 100),
                session_metadata=json.dumps({'difficulty': random.choice(['easy', 'medium', 'hard'])})
            )
            
            db.session.add(session)
            db.session.flush()  # Get the session ID
            
            # Generate 10-20 moves per game
            for move_num in range(random.randint(10, 20)):
                move_time = started_at + timedelta(minutes=random.randint(0, 30))
                
                move = PlayerMove(
                    session_id=session.id,
                    player_id=player_id,
                    move_type=random.choice(move_types),
                    move_details=json.dumps({
                        'position': [random.randint(0, 100), random.randint(0, 100)],
                        'intensity': random.random()
                    }),
                    timestamp=move_time,
                    outcome=random.choice(outcomes),
                    effectiveness=random.random()
                )
                db.session.add(move)
            
            # Generate opponent moves
            for move_num in range(random.randint(10, 20)):
                move_time = started_at + timedelta(minutes=random.randint(0, 30))
                
                opp_move = PlayerMove(
                    session_id=session.id,
                    player_id=opponent_id,
                    move_type=random.choice(move_types),
                    move_details=json.dumps({
                        'position': [random.randint(0, 100), random.randint(0, 100)],
                        'intensity': random.random()
                    }),
                    timestamp=move_time,
                    outcome=random.choice(outcomes),
                    effectiveness=random.random()
                )
                db.session.add(opp_move)
        
        db.session.commit()
        
        print("✅ Sample data generated successfully!")
        print(f"   📁 Database: gaming_analytics.db")
        print(f"   👤 Player ID: {player_id}")
        print(f"   👹 Opponent ID: {opponent_id}")
        print(f"   🎮 Games created: 20")
        print(f"   🕹️ Total moves recorded: ~300-400")
        print("")
        print("You can now:")
        print("1. Start the backend: python backend/app.py")
        print("2. Open the frontend: frontend/index.html")
        print("3. Use the IDs above in the dashboard")


if __name__ == '__main__':
    generate_sample_data()
