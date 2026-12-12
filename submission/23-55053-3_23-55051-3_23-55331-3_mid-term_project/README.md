# Dhaka Bus Route Finder & Fare Feedback System

CSC 4162 Programming in Python, Fall 2026–27 (Mid-Term Project)

This app helps people find local bus routes in Dhaka and see the official BRTA fare.
It also checks if the conductor charged extra (overcharge check), and passengers can
give feedback. An admin can add, update and delete routes and see an analysis report
made with NumPy.

## How to run

```bash
pip install numpy        # already included with Anaconda
python main.py
```

Admin login: `admin` / `admin123` (can be changed in `data/admin.json`)

## File Structure

| File | Purpose |
|------|---------|
| `main.py` | Starts the program (opens the GUI) |
| `models.py` | `BusRoute`, `Feedback` classes + constant tuples |
| `manager.py` | `BusManager`: json load/save, CRUD, search, feedback |
| `analyzer.py` | `Analyzer`: average rating, overcharge and top routes with NumPy |
| `gui.py` | Tkinter Home, Passenger (3 tabs), Admin (3 tabs) |
| `data/buses.json` | 112 routes, 1311 stop entries, 387 different places |
| `data/feedback.json` | 18 sample feedbacks |
| `data/admin.json` | Admin username/password |

## Fare Formula

```
distance = abs(to_km - from_km)
fare     = max(10, round(distance * 2.70))
student  = max(10, round(fare / 2))
overcharge = paid_fare - fare
```

## Features

- **Passenger:** Route Search (sort by cheapest / fewest stops, student half fare), Stop List
  (km + Bangla name + average rating), Give Feedback (3 rating categories + overcharge check)
- **Admin:** Login, Manage Routes (Load / Add / Update / Delete), All Routes table,
  Analysis Report (NumPy)
- If a json file is missing or broken, the program does not crash, it starts with empty data

## Source

- Dataset: BRTA Dhaka Metro Area Bus Fare List, via
  https://github.com/imamhossain94/dhaka-metro-area-bus-fare-list
- Fare rate: Govt gazette, Sept 2026 (Tk 2.70/km, minimum Tk 10)
