"""
Plant Care CLI - Plant Database Management
"""

import json
import os
import uuid
from datetime import datetime
from typing import List, Dict, Optional


class PlantManager:
    def __init__(self, data_file: str = "data/plants.json"):
        self.data_file = data_file
        self._ensure_data_file()
    
    def _ensure_data_file(self):
        """Ensure the data file exists."""
        if not os.path.exists(self.data_file):
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            self._save_data({"plants": []})
    
    def _load_data(self) -> Dict:
        """Load plants data from JSON file."""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"plants": []}
    
    def _save_data(self, data: Dict):
        """Save plants data to JSON file."""
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_plant(self, name: str, species: str, common_name: str,
                  water_freq: int, fertilize_freq: int = 30,
                  notes: str = "", light: str = "", humidity: str = "",
                  temperature: str = "") -> Dict:
        """Add a new plant to the collection."""
        data = self._load_data()
        
        plant = {
            "id": str(uuid.uuid4()),
            "name": name,
            "species": species,
            "common_name": common_name,
            "water_frequency_days": water_freq,
            "fertilize_frequency_days": fertilize_freq,
            "last_watered": datetime.now().date().isoformat(),
            "last_fertilized": datetime.now().date().isoformat(),
            "notes": notes,
            "light": light,
            "humidity": humidity,
            "temperature": temperature
        }
        
        data["plants"].append(plant)
        self._save_data(data)
        return plant
    
    def get_plant(self, identifier: str) -> Optional[Dict]:
        """Get a plant by name or ID."""
        data = self._load_data()
        for plant in data["plants"]:
            if plant["id"] == identifier or plant["name"].lower() == identifier.lower():
                return plant
        return None
    
    def list_plants(self) -> List[Dict]:
        """Get all plants."""
        data = self._load_data()
        return data["plants"]
    
    def update_plant(self, identifier: str, **updates) -> bool:
        """Update plant information."""
        data = self._load_data()
        for i, plant in enumerate(data["plants"]):
            if plant["id"] == identifier or plant["name"].lower() == identifier.lower():
                data["plants"][i].update(updates)
                self._save_data(data)
                return True
        return False
    
    def remove_plant(self, identifier: str) -> bool:
        """Remove a plant from the collection."""
        data = self._load_data()
        original_count = len(data["plants"])
        data["plants"] = [
            p for p in data["plants"]
            if p["id"] != identifier and p["name"].lower() != identifier.lower()
        ]
        
        if len(data["plants"]) < original_count:
            self._save_data(data)
            return True
        return False
    
    def record_watering(self, identifier: str) -> bool:
        """Record that a plant was watered."""
        return self.update_plant(identifier, last_watered=datetime.now().date().isoformat())
    
    def record_fertilizing(self, identifier: str) -> bool:
        """Record that a plant was fertilized."""
        return self.update_plant(identifier, last_fertilized=datetime.now().date().isoformat())
