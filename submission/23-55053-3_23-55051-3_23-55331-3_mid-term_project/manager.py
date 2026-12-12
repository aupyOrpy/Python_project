# manager.py
# BusManager: data load/save (json), route CRUD, search ar feedback.

import json
import os
from datetime import date

from models import BusRoute, Feedback, BUS_TYPES, RATING_RANGE
from i18n import t

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
BUS_FILE = os.path.join(DATA_DIR, "buses.json")
FEEDBACK_FILE = os.path.join(DATA_DIR, "feedback.json")
ADMIN_FILE = os.path.join(DATA_DIR, "admin.json")
SETTINGS_FILE = os.path.join(DATA_DIR, "settings.json")


def read_json(path, default):
    """File na thakle ba nosto hole crash na kore default return kore."""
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
        self.all_stops = set()  # set: shob unique stop naam
        self.load_data()

    # ---------- File handling ----------
    def load_data(self):
        for d in read_json(BUS_FILE, []):
            route = BusRoute.from_dict(d)
            self.routes[route.code] = route
        for d in read_json(FEEDBACK_FILE, []):
            self.feedbacks.append(Feedback.from_dict(d))
        self.refresh_stops()

    def save_data(self):
        write_json(BUS_FILE, [r.to_dict() for r in self.routes.values()])
        write_json(FEEDBACK_FILE, [f.to_dict() for f in self.feedbacks])

    def refresh_stops(self):
        self.all_stops = set()
        for route in self.routes.values():
            for name in route.stop_names():
                self.all_stops.add(name)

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

    # ---------- Search ----------
    def search_route(self, frm, to, student=False):
        if frm == "" or to == "":
            raise ValueError(t("err_empty"))
        if frm == to:
            raise ValueError(t("err_same_stop"))
        if frm not in self.all_stops or to not in self.all_stops:
            raise ValueError(t("err_unknown_stop"))
        results = []
        for route in self.routes.values():
            if route.has_stop(frm) and route.has_stop(to):
                results.append({
                    "code": route.code,
                    "route_name": route.route_name,
                    "operator": route.operator,
                    "stops": route.count_stops(frm, to),
                    "distance": route.distance(frm, to),
                    "fare": route.calculate_fare(frm, to, student),
                })
        results.sort(key=lambda r: r["fare"])   # default: kom bhara age
        return results

    # ---------- Feedback ----------
    def add_feedback(self, route_code, fare_r, driver_r, clean_r, frm, to, paid):
        """Validation kore feedback save kore. Return: (official fare, overcharge)."""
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
