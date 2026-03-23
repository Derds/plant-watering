#!/usr/bin/env python3
"""
Basic tests for PlantManager
"""

import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from plant_manager import PlantManager


def test_add_plant():
    """Test adding a plant."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    try:
        pm = PlantManager(temp_file)
        plant = pm.add_plant(
            name="Test Plant",
            species="Testus plantus",
            common_name="Test",
            water_freq=7
        )
        
        assert plant['name'] == "Test Plant"
        assert plant['species'] == "Testus plantus"
        assert plant['water_frequency_days'] == 7
        
        # Verify it was saved
        plants = pm.list_plants()
        assert len(plants) == 1
        assert plants[0]['name'] == "Test Plant"
        
        print("✅ test_add_plant passed")
    finally:
        os.unlink(temp_file)


def test_get_plant():
    """Test retrieving a plant."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    try:
        pm = PlantManager(temp_file)
        plant = pm.add_plant(
            name="Snake Plant",
            species="Sansevieria",
            common_name="Snake",
            water_freq=14
        )
        
        # Get by name
        retrieved = pm.get_plant("Snake Plant")
        assert retrieved is not None
        assert retrieved['name'] == "Snake Plant"
        
        # Get by ID
        retrieved = pm.get_plant(plant['id'])
        assert retrieved is not None
        
        print("✅ test_get_plant passed")
    finally:
        os.unlink(temp_file)


def test_record_watering():
    """Test recording watering."""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as f:
        temp_file = f.name
    
    try:
        pm = PlantManager(temp_file)
        pm.add_plant(
            name="Test Plant",
            species="Testus",
            common_name="Test",
            water_freq=7
        )
        
        # Record watering
        success = pm.record_watering("Test Plant")
        assert success
        
        plant = pm.get_plant("Test Plant")
        assert plant['last_watered'] is not None
        
        print("✅ test_record_watering passed")
    finally:
        os.unlink(temp_file)


def run_tests():
    """Run all tests."""
    print("\n🧪 Running Plant Manager Tests\n")
    test_add_plant()
    test_get_plant()
    test_record_watering()
    print("\n✅ All tests passed!\n")


if __name__ == "__main__":
    run_tests()
