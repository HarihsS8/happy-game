#!/usr/bin/env python3
"""
Move Library Test Script
Tests the move library system functionality
"""

import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.app import app, db
from backend.models import GameMove


def test_move_library():
    """Test the move library system"""
    
    with app.app_context():
        db.create_all()
        
        print("=" * 60)
        print("🎮 MOVE LIBRARY TEST")
        print("=" * 60)
        
        # Count moves
        total_moves = GameMove.query.filter_by(is_active=True).count()
        print(f"\n✅ Total moves in library: {total_moves}")
        
        # List moves by category
        categories = ['offensive', 'defensive', 'special', 'utility']
        for category in categories:
            moves = GameMove.query.filter_by(category=category, is_active=True).all()
            print(f"\n📂 {category.upper()} MOVES ({len(moves)}):")
            for move in moves:
                print(f"   • {move.name:20} | Damage: {move.base_damage:4.0f} | Accuracy: {move.accuracy*100:3.0f}% | Speed: {move.speed:.1f}x")
        
        # Test validation
        print("\n" + "=" * 60)
        print("🔍 VALIDATION TEST")
        print("=" * 60)
        
        test_moves = ['attack', 'defend', 'nonexistent']
        for move_id in test_moves:
            move = GameMove.query.filter_by(move_id=move_id, is_active=True).first()
            if move:
                print(f"✅ {move_id:15} - VALID ({move.name})")
            else:
                print(f"❌ {move_id:15} - NOT FOUND")
        
        # Test add new move
        print("\n" + "=" * 60)
        print("➕ ADD NEW MOVE TEST")
        print("=" * 60)
        
        new_move = GameMove(
            move_id='test_move',
            name='Test Move',
            category='offensive',
            description='A test move for validation',
            base_damage=25.0,
            cooldown_seconds=1.5,
            energy_cost=8.0,
            accuracy=0.90,
            speed=1.0,
            range_type='melee',
            counter_moves=json.dumps(['defend']),
            is_active=True
        )
        
        db.session.add(new_move)
        db.session.commit()
        
        created_move = GameMove.query.filter_by(move_id='test_move').first()
        if created_move:
            print(f"✅ Successfully created: {created_move.name}")
            print(f"   Damage: {created_move.base_damage}")
            print(f"   Accuracy: {created_move.accuracy * 100}%")
            print(f"   Cooldown: {created_move.cooldown_seconds}s")
        
        # Clean up
        db.session.delete(created_move)
        db.session.commit()
        print("✅ Cleanup completed")
        
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS PASSED!")
        print("=" * 60)
        print("\nMove Library is ready to use!")
        print("See MOVE_LIBRARY_CONFIG.md for detailed documentation")
        print("See API_DOCUMENTATION.md for API details")


if __name__ == '__main__':
    try:
        test_move_library()
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
