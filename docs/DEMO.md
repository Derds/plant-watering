# Plant Care CLI - Feature Demo

## All Available Commands Demo

### 1. Quick Plant Lookup (NEW!)
Get instant care information without typing "care":
```bash
$ ./plant-care "snake plant"
🌿 SNAKE PLANT CARE GUIDE
==================================================
Scientific name: Sansevieria trifasciata
💧 Watering: Every 14 days
🌱 Fertilizing: Every 60 days
🧪 Nutrients: Balanced 10-10-10 fertilizer (diluted to half strength)
☀️  Light: Low to bright indirect light
...
```

### 2. Overdue Watering Alerts (NEW!)
See which plants are most overdue for watering:
```bash
$ ./plant-care overdue-water
🔴 OVERDUE FOR WATERING
==================================================
⚠️  Snakey
   Type: Snake Plant
   Should have been watered: 2026-03-15
   Status: 9 days overdue!
```

### 3. Overdue Fertilizing with Nutrients (NEW!)
See what needs fertilizing and what nutrients to use:
```bash
$ ./plant-care overdue-fertilize
🌱 OVERDUE FOR FERTILIZING
==================================================
⚠️  Kitchen Buddy
   Type: Pothos
   Should have been fertilized: 2026-03-03
   Status: 21 days overdue!
   🧪 Nutrients needed: Balanced 20-20-20 liquid fertilizer
```

### 4. Manual Date Updates (NEW!)
Adjust dates if you forgot to log or made a mistake:
```bash
$ ./plant-care update-watered "Snakey" 2026-03-15
✅ Updated watering date for 'Snakey' to 2026-03-15
   Next watering: 2026-03-29

$ ./plant-care update-fertilized "Fred" 2026-02-20
✅ Updated fertilizing date for 'Fred' to 2026-02-20
   Next fertilizing: 2026-03-22
```

### 5. Standard Commands

#### Add plants
```bash
$ ./plant-care add "Pothos" --nickname "Viny" --notes "In the bathroom"
✅ Added Viny to your collection!
```

#### List all plants
```bash
$ ./plant-care list
🌿 YOUR PLANT COLLECTION (3 plants)
============================================================
⚠️  Snakey
   Type: Snake Plant (Sansevieria trifasciata)
   Next watering: 2026-03-15 (overdue by 9 day(s))
...
```

#### Check watering schedule
```bash
$ ./plant-care watering commence
💧 WATERING SCHEDULE
==================================================
⚠️  Plants needing water:
   🔴 Snakey - overdue by 9 day(s)
   🟡 Kitchen Buddy - tomorrow
```

#### Record watering
```bash
$ ./plant-care water "Snakey"
✅ Recorded watering for 'Snakey'
   Next watering: 2026-04-06
```

## Command Summary

| Command | Description |
|---------|-------------|
| `plant-care "pothos"` | Quick care lookup |
| `plant-care overdue-water` | Most overdue for watering |
| `plant-care overdue-fertilize` | Most overdue for fertilizing (with nutrients) |
| `plant-care update-watered <name> <date>` | Set last watered date |
| `plant-care update-fertilized <name> <date>` | Set last fertilized date |
| `plant-care watering commence` | See what needs attention |
| `plant-care water <name>` | Record watering today |
| `plant-care fertilize <name>` | Record fertilizing today |

## Workflow Example

```bash
# Morning routine
./plant-care overdue-water
./plant-care overdue-fertilize

# Water the overdue plants
./plant-care water "Snakey"
./plant-care water "Kitchen Buddy"

# Quick care check before buying a new plant
./plant-care "spider plant"

# Add the new plant
./plant-care add "Spider Plant" --nickname "Spidey"
```
