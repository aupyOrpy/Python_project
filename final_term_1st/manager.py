# manager.py
# BusManager: data load/save (json), route CRUD, search and feedback.

import json
import os
from datetime import date, datetime

from models import BusRoute, Feedback, BUS_TYPES, RATING_RANGE
from i18n import t

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
BUS_FILE = os.path.join(DATA_DIR, "buses.json")
FEEDBACK_FILE = os.path.join(DATA_DIR, "feedback.json")
ADMIN_FILE = os.path.join(DATA_DIR, "admin.json")
SETTINGS_FILE = os.path.join(DATA_DIR, "settings.json")
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")


def read_json(path, default):
    """Returns the default value instead of crashing if the file is missing or broken."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("File not found:", path, "-> starting with empty data")
        return default
    except json.JSONDecodeError:
        print("File is corrupted:", path, "-> starting with empty data")
        return default


def write_json(path, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class BusManager:
    def __init__(self):
        self.routes = {}        # dictionary: {code: BusRoute}
        self.feedbacks = []     # list of Feedback
        self.all_stops = set()  # set: all unique stop names
        self.bn_to_en = {}      # dictionary: {bangla name: english name}
        self.history = []       # list: search history (dict)
        self.load_data()

    # ---------- File handling ----------
    def load_data(self):
        for d in read_json(BUS_FILE, []):
            route = BusRoute.from_dict(d)
            self.routes[route.code] = route
        for d in read_json(FEEDBACK_FILE, []):
            self.feedbacks.append(Feedback.from_dict(d))
        self.history = read_json(HISTORY_FILE, [])
        if not isinstance(self.history, list):   # use an empty list if the file does not hold a list
            self.history = []
        self.refresh_stops()

    def save_data(self):
        write_json(BUS_FILE, [r.to_dict() for r in self.routes.values()])
        write_json(FEEDBACK_FILE, [f.to_dict() for f in self.feedbacks])

    def refresh_stops(self):
        self.all_stops = set()
        self.bn_to_en = {}
        for route in self.routes.values():
            for s in route.stops:
                self.all_stops.add(s["name"])
                # keep the Bangla name in the dictionary (so users can search in Bangla)
                if s.get("name_bn", "") != "":
                    self.bn_to_en[s["name_bn"]] = s["name"]

    def check_login(self, username, password):
        admin = read_json(ADMIN_FILE, {"username": "admin", "password": "admin123"})
        return username == admin.get("username") and password == admin.get("password")

    # ---------- Route CRUD ----------
    def validate_route(self, code, route_name, bus_type, stops):
        if code == "" or route_name == "":
            raise ValueError(t("err_empty"))
        if bus_type not in BUS_TYPES:
            raise ValueError(t("err_bus_type", types=", ".join(BUS_TYPES)))
        if len(stops) < 2:
            raise ValueError(t("err_min_stops"))

    def add_route(self, code, route_name, operator, bus_type, stops):
        self.validate_route(code, route_name, bus_type, stops)
        if code in set(self.routes.keys()):
            raise ValueError(t("err_route_exists", code=code))
        self.routes[code] = BusRoute(code, route_name, operator, bus_type, stops)
        self.refresh_stops()
        self.save_data()

    def update_route(self, code, route_name, operator, bus_type, stops):
        if code not in self.routes:
            raise ValueError(t("err_no_bus_code", code=code))
        self.validate_route(code, route_name, bus_type, stops)
        self.routes[code] = BusRoute(code, route_name, operator, bus_type, stops)
        self.refresh_stops()
        self.save_data()

    def delete_route(self, code):
        if code not in self.routes:
            raise ValueError(t("err_no_bus_code", code=code))
        del self.routes[code]
        self.refresh_stops()
        self.save_data()

    # ---------- Smart stop search ----------
    def clean_name(self, text):
        """Lowercase and remove spaces and "-": "Mirpur-10" -> "mirpur10"."""
        return text.lower().replace(" ", "").replace("-", "")

    def find_stop(self, text):
        """Turns what the user typed (English / Bangla / partial) into the real stop name."""
        text = text.strip()
        if text == "":
            raise ValueError(t("err_empty"))

        # a) exact English name match
        if text in self.all_stops:
            return text

        # b) exact Bangla name match
        if text in self.bn_to_en:
            return self.bn_to_en[text]

        # c) match after ignoring spaces, "-" and upper/lower case
        typed = self.clean_name(text)
        for name in sorted(self.all_stops):
            if self.clean_name(name) == typed:
                return name

        # d) partial name: is the typed text inside a stop name
        matches = []
        for name in sorted(self.all_stops):
            if typed in self.clean_name(name):
                matches.append(name)
        for bn, en in self.bn_to_en.items():
            if text in bn and en not in matches:
                matches.append(en)

        if len(matches) == 1:
            return matches[0]
        elif len(matches) > 1:
            # if many stops match, show the first 5 as suggestions
            raise ValueError(t("err_many_stops", text=text, names=", ".join(matches[:5])))
        else:
            raise ValueError(t("err_unknown_stop"))

    # ---------- Search ----------
    def search_route(self, frm, to, student=False):
        if frm.strip() == "" or to.strip() == "":
            raise ValueError(t("err_empty"))
        frm = self.find_stop(frm)
        to = self.find_stop(to)
        if frm == to:
            raise ValueError(t("err_same_stop"))
        results = []
        for route in self.routes.values():
            if route.has_stop(frm) and route.has_stop(to):
                results.append({
                    "type": "direct",
                    "code": route.code,
                    "route_name": route.route_name,
                    "operator": route.operator,
                    "stops": route.count_stops(frm, to),
                    "distance": route.distance(frm, to),
                    "fare": route.calculate_fare(frm, to, student),
                    "change_at": "-",
                })
        results.sort(key=lambda r: r["fare"])   # default: lowest fare first
        return results

    def search_transfer(self, frm, to, student=False):
        """If there is no direct bus, find ways to go with one bus change."""
        frm = self.find_stop(frm)
        to = self.find_stop(to)
        best = {}   # dictionary: {(A code, B code): cheapest option}
        for a in self.routes.values():
            if not a.has_stop(frm):
                continue
            for b in self.routes.values():
                if b.code == a.code or not b.has_stop(to):
                    continue
                # stops that are on both A and B (set intersection)
                common = set(a.stop_names()) & set(b.stop_names())
                common.discard(frm)
                common.discard(to)
                for x in common:
                    fare = a.calculate_fare(frm, x, student) + b.calculate_fare(x, to, student)
                    key = (a.code, b.code)   # tuple key
                    # keep it if there is no cheaper option yet for this (A, B) pair
                    if key not in best or fare < best[key]["fare"]:
                        best[key] = {
                            "type": "transfer",
                            "code": a.code + " → " + b.code,
                            "codes": key,
                            "route_name": a.route_name + " → " + b.route_name,
                            "change_at": x,
                            "stops": a.count_stops(frm, x) + b.count_stops(x, to),
                            "distance": round(a.distance(frm, x) + b.distance(x, to), 2),
                            "fare": fare,
                        }
        results = list(best.values())
        results.sort(key=lambda r: r["fare"])   # lowest fare first
        return results[:10]                     # only the first 10

    # ---------- Search history ----------
    def save_history_entry(self, frm, to, result_count, kind):
        """Saves every search to history.json. kind: direct / transfer / none."""
        entry = {
            "from": frm,
            "to": to,
            "date": date.today().isoformat(),
            "time": datetime.now().strftime("%H:%M"),
            "results": result_count,
            "kind": kind,
        }
        self.history.append(entry)
        write_json(HISTORY_FILE, self.history)

    def clear_history(self):
        self.history = []
        write_json(HISTORY_FILE, self.history)

    # ---------- Feedback ----------
    def add_feedback(self, route_code, fare_r, driver_r, clean_r, frm, to, paid):
        """Validates and saves feedback. Returns: (official fare, overcharge)."""
        if route_code not in self.routes:
            raise ValueError(t("err_no_bus"))
        if frm == "" or to == "":
            raise ValueError(t("err_empty"))
        if frm == to:
            raise ValueError(t("err_same_stop"))

        low, high = RATING_RANGE
        try:
            ratings = [int(fare_r), int(driver_r), int(clean_r)]
        except ValueError:
            raise ValueError(t("err_rating", low=low, high=high))
        for r in ratings:
            if r < low or r > high:
                raise ValueError(t("err_rating", low=low, high=high))

        try:
            paid = float(paid)
        except ValueError:
            raise ValueError(t("err_amount"))
        if paid <= 0:
            raise ValueError(t("err_amount"))

        route = self.routes[route_code]
        official = route.calculate_fare(frm, to)
        fb = Feedback(route_code, ratings[0], ratings[1], ratings[2],
                      frm, to, paid, date.today().isoformat())
        self.feedbacks.append(fb)
        self.save_data()
        return official, fb.overcharge(official)
