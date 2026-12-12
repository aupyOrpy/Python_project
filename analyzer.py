# analyzer.py
# Feedback statistics with NumPy (average rating, overcharge, top routes).

import numpy as np

from i18n import t


class Analyzer:
    def __init__(self, manager):
        self.manager = manager

    def route_avg_rating(self, code):
        """Average of each rating category for one route. None if there is no feedback."""
        fbs = [f for f in self.manager.feedbacks if f.route_code == code]
        if len(fbs) == 0:
            return None
        fare = np.array([f.fare_rating for f in fbs])
        driver = np.array([f.driver_rating for f in fbs])
        clean = np.array([f.clean_rating for f in fbs])
        return {
            "fare": float(np.round(np.mean(fare), 2)),
            "driver": float(np.round(np.mean(driver), 2)),
            "clean": float(np.round(np.mean(clean), 2)),
            "overall": float(np.round(np.mean([fare, driver, clean]), 2)),
            "count": len(fbs),
        }

    def rating_label(self, rating):
        """Turn a rating number into a simple label (if / elif / else)."""
        if rating >= 4:
            return t("rating_good")
        elif rating >= 3:
            return t("rating_average")
        else:
            return t("rating_poor")

    def recommend_score(self, result):
        """Score for a search result. The lower the score, the better the route."""
        # two route codes for a transfer, one for a direct bus
        if result.get("type") == "transfer":
            codes = result["codes"]
        else:
            codes = (result["code"],)

        ratings = []
        for code in codes:
            avg = self.route_avg_rating(code)
            if avg:
                ratings.append(avg["overall"])

        if len(ratings) > 0:
            rating_penalty = (5 - np.mean(ratings)) * 3   # lower rating gives a higher penalty
        else:
            rating_penalty = 6                            # no feedback: use a middle value

        score = result["fare"] + result["stops"] * 1 + rating_penalty
        if result.get("type") == "transfer":
            score = score + 10                            # extra cost for changing buses
        return round(float(score), 2)

    def overcharge_list(self):
        """List of overcharge (paid - official) for every feedback."""
        values = []
        for f in self.manager.feedbacks:
            route = self.manager.routes.get(f.route_code)
            if route and route.has_stop(f.frm) and route.has_stop(f.to):
                values.append(f.overcharge(route.calculate_fare(f.frm, f.to)))
        return values

    def overcharge_summary(self):
        values = np.array(self.overcharge_list())
        if len(values) == 0:
            return None
        return {
            "avg": float(np.round(np.mean(values), 2)),
            "median": float(np.median(values)),
            "max": float(np.max(values)),
            "min": float(np.min(values)),
            "overcharged": int(np.sum(values > 0)),
            "total": len(values),
        }

    def top_routes(self, n=5):
        """Best n routes by overall rating: [(code, rating), ...]"""
        rated = []
        for code in set(f.route_code for f in self.manager.feedbacks):
            avg = self.route_avg_rating(code)
            if avg:
                rated.append((code, avg["overall"]))
        rated.sort(key=lambda x: x[1], reverse=True)
        return rated[:n]

    def report_text(self):
        lines = [t("rep_title"), ""]
        lines.append(t("rep_routes", n=len(self.manager.routes)))
        lines.append(t("rep_stops", n=len(self.manager.all_stops)))
        lines.append(t("rep_feedback", n=len(self.manager.feedbacks)))
        lines.append("")

        oc = self.overcharge_summary()
        lines.append(t("rep_oc_head"))
        if oc:
            lines.append(t("rep_oc_avg", v=oc["avg"]))
            lines.append(t("rep_oc_median", v=oc["median"]))
            lines.append(t("rep_oc_max", v=oc["max"]))
            lines.append(t("rep_oc_count", n=oc["overcharged"], total=oc["total"]))
        else:
            lines.append(t("rep_no_feedback"))
        lines.append("")

        top = self.top_routes(5)
        lines.append(t("rep_top_head"))
        for i, (code, rating) in enumerate(top, 1):
            name = self.manager.routes[code].route_name if code in self.manager.routes else ""
            lines.append(f"{i}. {code}  {rating}/5 ({self.rating_label(rating)})  {name}")
        if top:
            ratings = np.array([r for _, r in top])
            worst = self.top_routes(len(self.manager.routes))[-1]
            lines.append("")
            lines.append(t("rep_best", code=top[0][0], v=np.max(ratings)))
            lines.append(t("rep_worst", code=worst[0], v=worst[1]))
        lines.append("")

        lines.append(t("rep_avg_head"))
        for code in sorted(set(f.route_code for f in self.manager.feedbacks)):
            a = self.route_avg_rating(code)
            lines.append(t("rep_avg_row", code=code, fare=a["fare"], driver=a["driver"],
                                  clean=a["clean"], n=a["count"]))
        return "\n".join(lines)
