#!/usr/bin/env python3
"""
Plant Care CLI - Main CLI Interface
"""

import sys
import os
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from plant_manager import PlantManager
from care_scheduler import CareScheduler
from plant_api import PlantAPI
from utils import format_days_message, days_until, next_watering_date


def load_config():
    """Load configuration."""
    config_file = "config.json"
    try:
        with open(config_file, 'r') as f:
            return json.load(f)
    except:
        return {"preferences": {"reminder_days_ahead": 2}}


def cmd_setup():
    """Setup the plant care system."""
    print("\n🌱 Welcome to Plant Care CLI!")
    print("="*50)
    print("\n Setting up your plant collection...")
    
    pm = PlantManager()
    print(f"✅ Data file created at: data/plants.json")
    print("\n💡 Get started:")
    print("   plant-care add \"Snake Plant\" --nickname \"Fred\"")
    print("   plant-care list")
    print("   plant-care watering commence")
    print("")


def cmd_add(args):
    """Add a new plant."""
    if len(args) < 1:
        print("❌ Usage: plant-care add <plant_type> [--nickname <name>] [--notes <notes>]")
        return
    
    plant_type = args[0]
    nickname = None
    notes = ""
    
    # Parse arguments
    i = 1
    while i < len(args):
        if args[i] == "--nickname" and i + 1 < len(args):
            nickname = args[i + 1]
            i += 2
        elif args[i] == "--notes" and i + 1 < len(args):
            notes = args[i + 1]
            i += 2
        else:
            i += 1
    
    # Search for plant info
    api = PlantAPI()
    plant_info = api.search_plant(plant_type)
    
    if not plant_info:
        print(f"❌ Plant '{plant_type}' not found in database.")
        print(f"\n📚 Available plants: {', '.join(api.list_available_plants())}")
        return
    
    # Add to collection
    pm = PlantManager()
    name = nickname if nickname else f"My {plant_info['common_name']}"
    
    plant = pm.add_plant(
        name=name,
        species=plant_info['species'],
        common_name=plant_info['common_name'],
        water_freq=plant_info['water_frequency_days'],
        fertilize_freq=plant_info['fertilize_frequency_days'],
        notes=notes,
        light=plant_info.get('light', ''),
        humidity=plant_info.get('humidity', ''),
        temperature=plant_info.get('temperature', '')
    )
    
    print(f"\n✅ Added {plant['name']} to your collection!")
    print(f"   Species: {plant['species']}")
    print(f"   Water every: {plant['water_frequency_days']} days")
    print(f"   Fertilize every: {plant['fertilize_frequency_days']} days")
    print("")


def cmd_list():
    """List all plants."""
    pm = PlantManager()
    plants = pm.list_plants()
    
    if not plants:
        print("\n🌱 No plants in your collection yet.")
        print("   Add one with: plant-care add \"Snake Plant\"")
        print("")
        return
    
    print(f"\n🌿 YOUR PLANT COLLECTION ({len(plants)} plants)")
    print("="*60)
    
    for plant in plants:
        next_water = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
        days = days_until(next_water)
        water_msg = format_days_message(days)
        status = "⚠️ " if days < 0 else "💧"
        
        print(f"\n{status} {plant['name']}")
        print(f"   Type: {plant['common_name']} ({plant['species']})")
        print(f"   Next watering: {next_water} ({water_msg})")
        if plant.get('notes'):
            print(f"   Notes: {plant['notes']}")
    print("")


def cmd_care(args):
    """Show care information for a plant type."""
    if len(args) < 1:
        print("❌ Usage: plant-care care <plant_type>")
        return
    
    plant_type = " ".join(args)
    api = PlantAPI()
    print(api.get_care_info(plant_type))
    print("")


def cmd_watering_commence():
    """Show plants that need watering soon."""
    pm = PlantManager()
    plants = pm.list_plants()
    
    if not plants:
        print("\n🌱 No plants to water yet!")
        return
    
    config = load_config()
    scheduler = CareScheduler(plants, config['preferences']['reminder_days_ahead'])
    due = scheduler.get_due_plants()
    
    print("\n💧 WATERING SCHEDULE")
    print("="*50)
    
    if due['water']:
        print("\n⚠️  Plants needing water:")
        for plant in due['water']:
            next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
            days = days_until(next_date)
            msg = format_days_message(days)
            icon = "🔴" if plant['status'] == 'overdue' else "🟡"
            print(f"   {icon} {plant['name']} - {msg}")
    else:
        print("\n✅ All plants are well watered!")
    
    if due['fertilize']:
        print("\n\n🌱 Plants needing fertilizer:")
        for plant in due['fertilize']:
            next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
            days = days_until(next_date)
            msg = format_days_message(days)
            icon = "🔴" if plant['status'] == 'overdue' else "🟡"
            print(f"   {icon} {plant['name']} - {msg}")
    
    print("")


def cmd_overdue_water(short=False):
    """Show plants most overdue for watering."""
    pm = PlantManager()
    plants = pm.list_plants()
    
    if not plants:
        if not short:
            print("\n🌱 No plants in collection yet!")
        return
    
    # Calculate overdue plants
    overdue = []
    for plant in plants:
        next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
        days = days_until(next_date)
        if days < 0:
            overdue.append((plant, days))
    
    if not overdue:
        if short:
            print("✅ No plants overdue")
        else:
            print("\n✅ No plants are overdue for watering!")
            print("")
        return
    
    # Sort by most overdue first (most negative days)
    overdue.sort(key=lambda x: x[1])
    
    if short:
        for plant, days in overdue:
            print(f"🔴 {plant['name']}: {abs(days)} days overdue")
    else:
        print("\n🔴 OVERDUE FOR WATERING")
        print("="*50)
        for plant, days in overdue:
            next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
            print(f"\n⚠️  {plant['name']}")
            print(f"   Type: {plant['common_name']}")
            print(f"   Should have been watered: {next_date}")
            print(f"   Status: {abs(days)} days overdue!")
        print("")


def cmd_overdue_fertilize(short=False):
    """Show plants most overdue for fertilizing with nutrient info."""
    pm = PlantManager()
    plants = pm.list_plants()
    
    if not plants:
        if not short:
            print("\n🌱 No plants in collection yet!")
        return
    
    # Calculate overdue plants
    overdue = []
    for plant in plants:
        next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
        days = days_until(next_date)
        if days < 0:
            overdue.append((plant, days))
    
    if not overdue:
        if short:
            print("✅ No plants overdue")
        else:
            print("\n✅ No plants are overdue for fertilizing!")
            print("")
        return
    
    # Sort by most overdue first
    overdue.sort(key=lambda x: x[1])
    
    if short:
        for plant, days in overdue:
            print(f"🌱 {plant['name']}: {abs(days)} days overdue")
    else:
        # Get nutrient info from API
        api = PlantAPI()
        
        print("\n🌱 OVERDUE FOR FERTILIZING")
        print("="*50)
        for plant, days in overdue:
            next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
            plant_info = api.search_plant(plant['common_name'])
            nutrients = plant_info.get('nutrients', 'Balanced houseplant fertilizer') if plant_info else 'Balanced houseplant fertilizer'
            
            print(f"\n⚠️  {plant['name']}")
            print(f"   Type: {plant['common_name']}")
            print(f"   Should have been fertilized: {next_date}")
            print(f"   Status: {abs(days)} days overdue!")
            print(f"   🧪 Nutrients needed: {nutrients}")
        print("")


def cmd_overdue_short():
    """Show combined short view of both watering and fertilizing overdue status."""
    pm = PlantManager()
    plants = pm.list_plants()
    
    if not plants:
        return
    
    # Calculate overdue plants for watering
    overdue_water = []
    for plant in plants:
        next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
        days = days_until(next_date)
        if days < 0:
            overdue_water.append((plant, days))
    
    # Calculate overdue plants for fertilizing
    overdue_fertilize = []
    for plant in plants:
        next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
        days = days_until(next_date)
        if days < 0:
            overdue_fertilize.append((plant, days))
    
    # Sort by most overdue first
    overdue_water.sort(key=lambda x: x[1])
    overdue_fertilize.sort(key=lambda x: x[1])
    
    # Display watering status
    if overdue_water:
        print("💧 OVERDUE WATERING:")
        for plant, days in overdue_water:
            print(f"  🔴 {plant['name']}: {abs(days)} days overdue")
    else:
        print("💧 WATERING: ✅ All up to date")
    
    print("")
    
    # Display fertilizing status
    if overdue_fertilize:
        print("🌱 OVERDUE FERTILIZING:")
        for plant, days in overdue_fertilize:
            print(f"  🌱 {plant['name']}: {abs(days)} days overdue")
    else:
        print("🌱 FERTILIZING: ✅ All up to date")


def cmd_update_watered(args):
    """Update the last watered date for a plant."""
    if len(args) < 2:
        print("❌ Usage: plant-care update-watered <plant_name> <date>")
        print("   Date format: YYYY-MM-DD")
        print("   Example: plant-care update-watered \"Snakey\" 2026-03-15")
        return
    
    plant_name = " ".join(args[:-1])
    date = args[-1]
    
    # Validate date format
    try:
        datetime.fromisoformat(date)
    except ValueError:
        print(f"❌ Invalid date format: {date}")
        print("   Use YYYY-MM-DD format (e.g., 2026-03-15)")
        return
    
    pm = PlantManager()
    if pm.update_plant(plant_name, last_watered=date):
        print(f"\n✅ Updated watering date for '{plant_name}' to {date}")
        plant = pm.get_plant(plant_name)
        next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
        print(f"   Next watering: {next_date}")
        print("")
    else:
        print(f"\n❌ Plant '{plant_name}' not found")
        print("")


def cmd_update_fertilized(args):
    """Update the last fertilized date for a plant."""
    if len(args) < 2:
        print("❌ Usage: plant-care update-fertilized <plant_name> <date>")
        print("   Date format: YYYY-MM-DD")
        print("   Example: plant-care update-fertilized \"Snakey\" 2026-03-01")
        return
    
    plant_name = " ".join(args[:-1])
    date = args[-1]
    
    # Validate date format
    try:
        datetime.fromisoformat(date)
    except ValueError:
        print(f"❌ Invalid date format: {date}")
        print("   Use YYYY-MM-DD format (e.g., 2026-03-01)")
        return
    
    pm = PlantManager()
    if pm.update_plant(plant_name, last_fertilized=date):
        print(f"\n✅ Updated fertilizing date for '{plant_name}' to {date}")
        plant = pm.get_plant(plant_name)
        next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
        print(f"   Next fertilizing: {next_date}")
        print("")
    else:
        print(f"\n❌ Plant '{plant_name}' not found")
        print("")


def cmd_water(args):
    """Record watering a plant."""
    if len(args) < 1:
        print("❌ Usage: plant-care water <plant_name>")
        return
    
    plant_name = " ".join(args)
    pm = PlantManager()
    
    if pm.record_watering(plant_name):
        print(f"\n✅ Recorded watering for '{plant_name}'")
        plant = pm.get_plant(plant_name)
        next_date = next_watering_date(plant['last_watered'], plant['water_frequency_days'])
        print(f"   Next watering: {next_date}")
        print("")
    else:
        print(f"\n❌ Plant '{plant_name}' not found")
        print("")


def cmd_fertilize(args):
    """Record fertilizing a plant."""
    if len(args) < 1:
        print("❌ Usage: plant-care fertilize <plant_name>")
        return
    
    plant_name = " ".join(args)
    pm = PlantManager()
    
    if pm.record_fertilizing(plant_name):
        print(f"\n✅ Recorded fertilizing for '{plant_name}'")
        plant = pm.get_plant(plant_name)
        next_date = next_watering_date(plant['last_fertilized'], plant['fertilize_frequency_days'])
        print(f"   Next fertilizing: {next_date}")
        print("")
    else:
        print(f"\n❌ Plant '{plant_name}' not found")
        print("")


def cmd_remove(args):
    """Remove a plant from the collection."""
    if len(args) < 1:
        print("❌ Usage: plant-care remove <plant_name>")
        return
    
    plant_name = " ".join(args)
    pm = PlantManager()
    
    plant = pm.get_plant(plant_name)
    if not plant:
        print(f"\n❌ Plant '{plant_name}' not found")
        return
    
    print(f"\n⚠️  Remove '{plant['name']}' from your collection?")
    response = input("   Type 'yes' to confirm: ")
    
    if response.lower() == 'yes':
        if pm.remove_plant(plant_name):
            print(f"✅ Removed '{plant['name']}'")
            print("")
    else:
        print("❌ Cancelled")
        print("")


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("\n🌱 Plant Care CLI")
        print("="*60)
        print("\nCommands:")
        print("  setup                        - Initial setup")
        print("  add <type>                   - Add a plant")
        print("  list                         - List all plants")
        print("  care <type>                  - Show care information")
        print("  <plant_type>                 - Quick care lookup (e.g., \"snake plant\")")
        print("\n  watering commence            - See what needs watering")
        print("  overdue-water                - Show most overdue for watering")
        print("  overdue-fertilize            - Show most overdue for fertilizing")
        print("\n  water <name>                 - Record watering today")
        print("  fertilize <name>             - Record fertilizing today")
        print("  update-watered <name> <date> - Set last watered date")
        print("  update-fertilized <name> <date> - Set last fertilized date")
        print("\n  remove <name>                - Remove a plant")
        print("\nExamples:")
        print("  plant-care add \"Snake Plant\" --nickname \"Fred\"")
        print("  plant-care \"snake plant\"")
        print("  plant-care watering commence")
        print("  plant-care overdue-water")
        print("  plant-care water Fred")
        print("  plant-care update-watered \"Fred\" 2026-03-15")
        print("")
        return
    
    command = sys.argv[1]
    args = sys.argv[2:]
    
    # Check for short flag
    has_short_flag = '--short' in args or '-s' in args
    if has_short_flag:
        args = [arg for arg in args if arg not in ['--short', '-s']]
    
    commands = {
        'setup': lambda: cmd_setup(),
        'add': lambda: cmd_add(args),
        'list': lambda: cmd_list(),
        'care': lambda: cmd_care(args),
        'water': lambda: cmd_water(args),
        'fertilize': lambda: cmd_fertilize(args),
        'remove': lambda: cmd_remove(args),
        'overdue-water': lambda: cmd_overdue_water(has_short_flag),
        'overdue-fertilize': lambda: cmd_overdue_fertilize(has_short_flag),
        'overdue-short': lambda: cmd_overdue_short(),
        'update-watered': lambda: cmd_update_watered(args),
        'update-fertilized': lambda: cmd_update_fertilized(args),
    }
    
    if command == "watering" and args and args[0] == "commence":
        cmd_watering_commence()
    elif command in commands:
        commands[command]()
    else:
        # Try as a plant type lookup (shorthand for care command)
        api = PlantAPI()
        if api.search_plant(command):
            cmd_care([command])
        else:
            print(f"❌ Unknown command or plant type: {command}")
            print("   Run 'plant-care' for help")


if __name__ == "__main__":
    main()
