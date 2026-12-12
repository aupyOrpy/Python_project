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
| `manager.py` | `BusManager`: json load/save, CRUD, smart stop search, direct + bus change search, feedback, history |
| `analyzer.py` | `Analyzer`: NumPy diye average rating, overcharge, top route, recommendation score |
| `gui.py` | Tkinter Home, Passenger (4 tab), Admin (3 tab) |
| `i18n.py` | Shob lekha English + Bangla te, `t("key")` diye nite hoy |
| `data/buses.json` | 112 route, 1311 stop entry, 387 alada jayga |
| `data/feedback.json` | 18 ta sample feedback |
| `data/admin.json` | Admin username/password |
| `data/history.json` | Search history (list), shuru-te khali `[]` |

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

## Final-Term Part 1 (Smart Search)

1. **Bangla + partial stop search:** `find_stop()` user-er lekha ke ashol stop naam-e bodlay.
   Order: English hubohu → Bangla hubohu (`বনানী`) → space/"-"/boro-choto haat baad diye
   (`mirpur 10`, `Mirpur10` → `Mirpur-10`) → ordhek naam (`Kazip` → `Kazipara`). Onek gula
   mile gele 5 ta suggestion shoho error dekhay. Search tab-er From/To box type korar shomoy
   dropdown filter kore (English ba Bangla).
2. **Bus change suggestion:** direct bus na thakle `search_transfer()` ekbar bus change kore
   jaoar upay khuje (route A ar route B-er common stop, set intersection diye). Protita (A, B)
   jora-r shobcheye kom bhara-r option, bhara onujayi sort, maximum 10 ta. Table-e notun
   "Change at" column.
3. **Best route recommendation:** `recommend_score()` (score kom = bhalo):
   `bhara + stop + rating penalty`. Rating penalty = `(5 - rating) * 3`, feedback na thakle 6.
   Bus change hole +10. Shobcheye kom score-er row holud "⭐ Recommended", ar notun
   "⭐ Recommended" sort button.
4. **Search history:** protita search (kichu na pele-o, kind = `none`) `data/history.json`-e save
   hoy: from, to, date, time, results, kind (`direct` / `transfer` / `none`). Passenger-er
   notun "🕘 History" tab-e shesh 20 ta search, "Search again" ar "Clear history" button.
   File na thakle ba nosto hole khali list diye shuru hoy.

Demo: `mirpur 10` → `Farmgate` (direct, 9 ta bus), `Mirpur-10` → `Sadarghat` (direct nai,
Shahbag-e bus change).
