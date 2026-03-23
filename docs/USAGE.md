# Usage Guide

## Basic Commands

### Setup
Initialize your plant care system:
```bash
./plant-care setup
```

### Adding Plants
Add a plant by its common name:
```bash
./plant-care add "Snake Plant"
```

Add with a custom nickname:
```bash
./plant-care add "Pothos" --nickname "Kitchen Vine"
```

Add with notes:
```bash
./plant-care add "Monstera" --nickname "Fred" --notes "By the window"
```

### Viewing Your Plants
List all plants:
```bash
./plant-care list
```

### Care Information
Get detailed care instructions:
```bash
./plant-care care "Snake Plant"
```

### Watering Schedule
See what needs watering:
```bash
./plant-care watering commence
```

Record watering:
```bash
./plant-care water "Kitchen Vine"
```

### Fertilizing
Record fertilizing:
```bash
./plant-care fertilize "Fred"
```

### Removing Plants
```bash
./plant-care remove "Kitchen Vine"
```

## Available Plant Types

Currently supported plants:
- Snake Plant
- Pothos
- Monstera
- Spider Plant
- Peace Lily
- Aloe Vera
- ZZ Plant

## Tips

- Use quotes around plant names with spaces
- The app calculates next watering dates automatically
- Edit `data/plants.json` directly if needed
- Configure reminder days in `config.json`
