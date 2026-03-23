"""
Plant Care CLI - Care Scheduling and Reminders
"""

from typing import List, Dict, Tuple
from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from utils import (
    days_until, next_watering_date, is_due_soon,
    is_overdue, format_days_message
)


class CareScheduler:
    def __init__(self, plants: List[Dict], reminder_days: int = 2):
        self.plants = plants
        self.reminder_days = reminder_days
    
    def get_watering_schedule(self) -> List[Tuple[Dict, int, str]]:
        """
        Get watering schedule for all plants.
        Returns list of (plant, days_until, next_date) sorted by urgency.
        """
        schedule = []
        for plant in self.plants:
            next_date = next_watering_date(
                plant["last_watered"],
                plant["water_frequency_days"]
            )
            days = days_until(next_date)
            schedule.append((plant, days, next_date))
        
        # Sort by days until watering (most urgent first)
        return sorted(schedule, key=lambda x: x[1])
    
    def get_fertilizing_schedule(self) -> List[Tuple[Dict, int, str]]:
        """
        Get fertilizing schedule for all plants.
        Returns list of (plant, days_until, next_date) sorted by urgency.
        """
        schedule = []
        for plant in self.plants:
            next_date = next_watering_date(
                plant["last_fertilized"],
                plant["fertilize_frequency_days"]
            )
            days = days_until(next_date)
            schedule.append((plant, days, next_date))
        
        return sorted(schedule, key=lambda x: x[1])
    
    def get_due_plants(self) -> Dict[str, List[Dict]]:
        """
        Get plants that need attention soon.
        Returns dict with 'water' and 'fertilize' lists.
        """
        water_due = []
        fertilize_due = []
        
        for plant in self.plants:
            # Check watering
            if is_overdue(plant["last_watered"], plant["water_frequency_days"]):
                water_due.append({**plant, "status": "overdue"})
            elif is_due_soon(plant["last_watered"], plant["water_frequency_days"], self.reminder_days):
                water_due.append({**plant, "status": "due_soon"})
            
            # Check fertilizing
            if is_overdue(plant["last_fertilized"], plant["fertilize_frequency_days"]):
                fertilize_due.append({**plant, "status": "overdue"})
            elif is_due_soon(plant["last_fertilized"], plant["fertilize_frequency_days"], self.reminder_days):
                fertilize_due.append({**plant, "status": "due_soon"})
        
        return {
            "water": water_due,
            "fertilize": fertilize_due
        }
    
    def format_schedule(self, schedule_type: str = "water") -> str:
        """Format schedule as a readable string."""
        if schedule_type == "water":
            schedule = self.get_watering_schedule()
            header = "💧 WATERING SCHEDULE"
            freq_key = "water_frequency_days"
        else:
            schedule = self.get_fertilizing_schedule()
            header = "🌱 FERTILIZING SCHEDULE"
            freq_key = "fertilize_frequency_days"
        
        if not schedule:
            return "No plants to display."
        
        output = [f"\n{header}\n" + "="*50]
        
        for plant, days, next_date in schedule:
            status_icon = "⚠️ " if days < 0 else "📅 " if days <= self.reminder_days else "✅ "
            days_msg = format_days_message(days)
            
            output.append(
                f"{status_icon}{plant['name']}\n"
                f"   Next: {next_date} ({days_msg})\n"
                f"   Frequency: every {plant[freq_key]} days"
            )
        
        return "\n".join(output)
