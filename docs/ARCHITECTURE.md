# Architecture Documentation

## Project Structure

```
plant-watering/
├── plant-care              # Main CLI executable
├── config.json            # User configuration
├── requirements.txt       # Python dependencies
├── README.md             # Project overview
│
├── data/                 # Data storage
│   ├── plants.json       # User's plant collection
│   └── sample_plants.json # Sample data
│
├── docs/                 # Documentation
│   ├── ARCHITECTURE.md   # This file
│   ├── SETUP.md         # Installation guide
│   ├── USAGE.md         # User guide
│   └── API.md           # API & data structures
│
├── src/                  # Source code
│   ├── __init__.py       # Package initialization
│   ├── cli.py            # CLI interface & commands
│   ├── plant_manager.py  # Plant CRUD operations
│   ├── care_scheduler.py # Watering schedule logic
│   ├── plant_api.py      # Plant information lookup
│   ├── plant_database.json # Plant care database
│   └── utils.py          # Date utilities
│
└── tests/                # Test suite
    └── test_plant_manager.py
```

## Module Responsibilities

### cli.py
- Command-line interface
- Argument parsing
- User interaction
- Command routing

### plant_manager.py
- CRUD operations for plants
- JSON file management
- Plant data validation
- Watering/fertilizing records

### care_scheduler.py
- Calculate watering schedules
- Determine due/overdue plants
- Format schedule displays
- Sort by urgency

### plant_api.py
- Plant information lookup
- Local plant database
- (Future) External API integration
- Care guide generation

### utils.py
- Date calculations
- Date formatting
- Schedule helpers
- Human-readable messages

## Data Flow

1. **User adds plant** → CLI → PlantAPI (lookup care info) → PlantManager (save)
2. **User checks schedule** → CLI → PlantManager (load plants) → CareScheduler (calculate) → Display
3. **User waters plant** → CLI → PlantManager (update date) → Save

## Design Principles

- **Separation of Concerns**: Each module has a single responsibility
- **No External Dependencies**: Uses only Python standard library
- **Human-Readable Data**: JSON storage for easy manual editing
- **Extensible**: Easy to add new plants or integrate APIs
- **Testable**: Pure functions with clear inputs/outputs

## Future Enhancements

- [ ] External API integration (Trefle.io, Perenual)
- [ ] Plant photos/images
- [ ] Growth tracking
- [ ] Calendar export
- [ ] Notification system
- [ ] Web interface
- [ ] Mobile app
