#!/usr/bin/env python3
"""
Tests for new CLI features
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from plant_api import PlantAPI
from utils import next_watering_date, days_until, is_overdue


def test_plant_api_nutrients():
    """Test that plant database includes nutrient info."""
    api = PlantAPI()
    
    snake = api.search_plant("snake plant")
    assert snake is not None
    assert "nutrients" in snake
    assert "fertilizer" in snake["nutrients"].lower()
    
    pothos = api.search_plant("pothos")
    assert pothos is not None
    assert "nutrients" in pothos
    
    print("✅ test_plant_api_nutrients passed")


def test_care_info_includes_nutrients():
    """Test that care info displays nutrient information."""
    api = PlantAPI()
    care_info = api.get_care_info("snake plant")
    
    assert "🧪 Nutrients:" in care_info
    assert "fertilizer" in care_info.lower()
    
    print("✅ test_care_info_includes_nutrients passed")


def test_overdue_calculation():
    """Test overdue calculation."""
    # Plant watered 30 days ago with 7 day frequency
    assert is_overdue("2026-02-22", 7) == True
    
    # Plant watered yesterday with 7 day frequency
    assert is_overdue("2026-03-22", 7) == False
    
    print("✅ test_overdue_calculation passed")


def test_plant_search_variations():
    """Test plant search with different inputs."""
    api = PlantAPI()
    
    # Exact match
    assert api.search_plant("snake plant") is not None
    
    # Case insensitive
    assert api.search_plant("Snake Plant") is not None
    assert api.search_plant("POTHOS") is not None
    
    # Partial match
    assert api.search_plant("snake") is not None
    
    print("✅ test_plant_search_variations passed")


def run_tests():
    """Run all tests."""
    print("\n🧪 Running New Features Tests\n")
    test_plant_api_nutrients()
    test_care_info_includes_nutrients()
    test_overdue_calculation()
    test_plant_search_variations()
    print("\n✅ All new feature tests passed!\n")


if __name__ == "__main__":
    run_tests()
