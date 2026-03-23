# API Documentation

## Plant Database

The local plant database is stored in `src/plant_database.json`.

### Data Structure

Each plant entry contains:
```json
{
  "species": "Scientific name",
  "common_name": "Common name",
  "water_frequency_days": 14,
  "fertilize_frequency_days": 60,
  "light": "Light requirements",
  "humidity": "Humidity preferences",
  "temperature": "Temperature range",
  "care_tips": ["Tip 1", "Tip 2"]
}
```

## Adding Plants to Database

Edit `src/plant_database.json` to add new plant types:

```json
{
  "new plant": {
    "species": "Plantus newus",
    "common_name": "New Plant",
    "water_frequency_days": 7,
    "fertilize_frequency_days": 30,
    "light": "Bright indirect",
    "humidity": "Medium",
    "temperature": "18-24°C",
    "care_tips": [
      "Tip about this plant",
      "Another helpful tip"
    ]
  }
}
```

## User Data Structure

Plants in `data/plants.json`:

```json
{
  "plants": [
    {
      "id": "uuid",
      "name": "My Plant Nickname",
      "species": "Scientific name",
      "common_name": "Common name",
      "water_frequency_days": 14,
      "fertilize_frequency_days": 60,
      "last_watered": "2026-03-23",
      "last_fertilized": "2026-02-01",
      "notes": "Custom notes",
      "light": "Light requirements",
      "humidity": "Humidity",
      "temperature": "Temperature"
    }
  ]
}
```

## Future API Integration

The `PlantAPI` class in `src/plant_api.py` can be extended to integrate with:

- **Trefle.io** - Comprehensive plant database API
- **Perenual** - Free plant care information
- Custom APIs

Add API tokens to `config.json`:
```json
{
  "api": {
    "trefle_token": "your_token_here",
    "perenual_token": "your_token_here"
  }
}
```
