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
| `manager.py` | `BusManager`: json load/save, CRUD, smart stop search, direct + bus change search, feedback, history |
| `analyzer.py` | `Analyzer`: average rating, overcharge, top routes and recommendation score with NumPy |
| `gui.py` | Tkinter Home, Passenger (4 tabs), Admin (3 tabs) |
| `i18n.py` | All text in English and Bangla, read with `t("key")` |
| `data/buses.json` | 112 routes, 1311 stop entries, 387 different places |
| `data/feedback.json` | 18 sample feedbacks |
| `data/admin.json` | Admin username/password |
| `data/history.json` | Search history (list), empty `[]` at the start |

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

## Final-Term Part 1 (Smart Search)

1. **Bangla + partial stop search:** `find_stop()` turns what the user typed into the real stop name.
   Order: exact English → exact Bangla (`বনানী`) → ignoring spaces, "-" and upper/lower case
   (`mirpur 10`, `Mirpur10` → `Mirpur-10`) → partial name (`Kazip` → `Kazipara`). If many stops
   match, it shows an error with 5 suggestions. While typing in the From/To boxes of the Search
   tab, the dropdown is filtered (English or Bangla).
2. **Bus change suggestion:** if there is no direct bus, `search_transfer()` looks for a way to go
   with one bus change (a common stop of route A and route B, found with set intersection). For
   each (A, B) pair it keeps the cheapest option, sorts by fare, and shows at most 10. The table
   has a new "Change at" column.
3. **Best route recommendation:** `recommend_score()` (lower score = better):
   `fare + stops + rating penalty`. Rating penalty = `(5 - rating) * 3`, or 6 if there is no
   feedback. A bus change adds +10. The row with the lowest score is yellow and marked
   "⭐ Recommended", and there is a new "⭐ Recommended" sort button.
4. **Search history:** every search (also one with no result, kind = `none`) is saved in
   `data/history.json`: from, to, date, time, results, kind (`direct` / `transfer` / `none`). The
   new Passenger "🕘 History" tab shows the last 20 searches, with "Search again" and
   "Clear history" buttons. If the file is missing or broken, it starts with an empty list.

Demo: `mirpur 10` → `Farmgate` (direct, 9 buses), `Mirpur-10` → `Sadarghat` (no direct bus,
change at Shahbag).
