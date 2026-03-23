# Plant Care CLI 🌱

A command-line tool to help you remember to water your plants and care for them properly.

## Features

- 🌿 **Add plants easily** - Just provide the common name, the app finds care information
- 💧 **Watering reminders** - Track when each plant needs watering
- 📋 **Care information** - Get detailed care instructions for each plant
- 📊 **Watering schedule** - See what needs attention next
- 📝 **Plant journal** - Keep notes about your plants

## Quick Start

```bash
# Setup
./plant-care setup

# Add a plant
./plant-care add "Snake Plant" --nickname "Fred"

# See what needs watering
./plant-care watering commence

# Mark plants as watered
./plant-care water "Fred"

# Get care information
./plant-care care "Snake Plant"

# List all your plants
./plant-care list
```

## Installation

```bash
cd plant-watering
pip3 install -r requirements.txt
chmod +x plant-care
```

Optionally, link to your PATH:
```bash
ln -s $(pwd)/plant-care /usr/local/bin/plant-care
```

## Documentation

See the [docs](docs/) folder for detailed documentation:
- [Setup Guide](docs/SETUP.md)
- [Usage Guide](docs/USAGE.md)
- [API Documentation](docs/API.md)

## Data Storage

Your plants are stored in `data/plants.json` - a simple, readable format you can edit manually if needed.

## License

MIT
