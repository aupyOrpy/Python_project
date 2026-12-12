# Dhaka Bus Route Finder & Fare Feedback System

CSC 4162 Programming in Python, Fall 2026–27 (Mid-Term Project)

Ei app diye Dhaka-r local bus route khuja jay, official BRTA bhara dekha jay, conductor
beshi bhara nile ta dhora jay (overcharge check), ar passenger feedback dite pare.
Admin route add/update/delete korte pare ar NumPy diye analysis report dekhte pare.

## Kivabe chalabo

```bash
pip install numpy        # Anaconda thakle already ache
python main.py
```

Admin login: `admin` / `admin123` (`data/admin.json` e change kora jay)

## File Structure

| File | Kaj |
|------|-----|
| `main.py` | Program shuru (GUI open kore) |
| `models.py` | `BusRoute`, `Feedback` class + constant tuple |
| `manager.py` | `BusManager`: json load/save, CRUD, search, feedback |
| `analyzer.py` | `Analyzer`: NumPy diye average rating, overcharge, top route |
| `gui.py` | Tkinter Home, Passenger (3 tab), Admin (3 tab) |
| `data/buses.json` | 112 route, 1311 stop entry, 387 alada jayga |
| `data/feedback.json` | 18 ta sample feedback |
| `data/admin.json` | Admin username/password |

## Fare Formula

```
distance = abs(to_km - from_km)
fare     = max(10, round(distance * 2.70))
student  = max(10, round(fare / 2))
overcharge = paid_fare - fare
```

## Features

- **Passenger:** Route Search (kom bhara / kom stop sort, student half fare), Stop List
  (km + Bangla naam + average rating), Give Feedback (3 category rating + overcharge check)
- **Admin:** Login, Manage Routes (Load / Add / Update / Delete), All Routes table,
  Analysis Report (NumPy)
- json file na thakle ba nosto hole program crash kore na, khali data diye shuru hoy

## Source

- Dataset: BRTA Dhaka Metro Area Bus Fare List, via
  https://github.com/imamhossain94/dhaka-metro-area-bus-fare-list
- Fare rate: Govt gazette, Sept 2026 (Tk 2.70/km, minimum Tk 10)
