# Setup Guide

## Installation

1. Navigate to the plant-watering directory:
```bash
cd ~/Documents/personal-projects/plant-watering
```

2. Make the script executable (if not already):
```bash
chmod +x plant-care
```

3. Run setup:
```bash
./plant-care setup
```

## Optional: Add to PATH

To use `plant-care` from anywhere:

```bash
# Create a symlink
ln -s $(pwd)/plant-care /usr/local/bin/plant-care

# Or add an alias to your shell config (~/.zshrc or ~/.bashrc)
alias plant-care="~/Documents/personal-projects/plant-watering/plant-care"
```

## Configuration

Edit `config.json` to customize:

```json
{
  "api": {
    "trefle_token": "",
    "perenual_token": ""
  },
  "preferences": {
    "reminder_days_ahead": 2,
    "default_water_frequency": 7
  }
}
```

## Data Files

- `data/plants.json` - Your plant collection (editable)
- `data/sample_plants.json` - Example plants for reference

## Testing with Sample Data

To test with sample plants:
```bash
cp data/sample_plants.json data/plants.json
./plant-care list
./plant-care watering commence
```
