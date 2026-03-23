"""
Plant Care CLI - Plant API Integration
"""

import json
import os
from typing import Optional, Dict, List


class PlantAPI:
    def __init__(self, api_token: str = ""):
        self.api_token = api_token
        self.db_file = os.path.join(os.path.dirname(__file__), 'plant_database.json')
        self.plant_db = self._load_database()
    
    def _load_database(self) -> Dict:
        """Load local plant database."""
        try:
            with open(self.db_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def search_plant(self, query: str) -> Optional[Dict]:
        """Search for plant information."""
        query_lower = query.lower().strip()
        
        # Try exact match first
        if query_lower in self.plant_db:
            return self.plant_db[query_lower]
        
        # Try partial match
        for plant_name, plant_data in self.plant_db.items():
            if query_lower in plant_name or plant_name in query_lower:
                return plant_data
        
        return None
    
    def get_care_info(self, plant_name: str) -> str:
        """Get detailed care information for a plant."""
        plant_data = self.search_plant(plant_name)
        
        if not plant_data:
            return f"❌ No information found for '{plant_name}'"
        
        output = [
            f"\n🌿 {plant_data['common_name'].upper()} CARE GUIDE",
            "="*50,
            f"Scientific name: {plant_data['species']}",
            "",
            "💧 Watering:",
            f"   Every {plant_data['water_frequency_days']} days",
            "",
            "🌱 Fertilizing:",
            f"   Every {plant_data['fertilize_frequency_days']} days",
            "",
            "🧪 Nutrients:",
            f"   {plant_data.get('nutrients', 'Balanced houseplant fertilizer')}",
            "",
            "☀️  Light:",
            f"   {plant_data['light']}",
            "",
            "💨 Humidity:",
            f"   {plant_data['humidity']}",
            "",
            "🌡️  Temperature:",
            f"   {plant_data['temperature']}",
            "",
            "📝 Care Tips:"
        ]
        
        for tip in plant_data.get("care_tips", []):
            output.append(f"   • {tip}")
        
        return "\n".join(output)
    
    def list_available_plants(self) -> List[str]:
        """List all plants in the database."""
        return sorted(self.plant_db.keys())
