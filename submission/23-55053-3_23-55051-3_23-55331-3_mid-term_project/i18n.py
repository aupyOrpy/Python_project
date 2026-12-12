# i18n.py
# All user-facing text in two languages: English ("en") and Bangla ("bn").
# Use t("key", name=value) to get the text in the current language.

LANGUAGES = ("en", "bn")
LANGUAGE_NAMES = {"en": "English", "bn": "বাংলা"}

_current = "en"

STRINGS = {
    "en": {
        # ----- Home -----
        "app_title": "Dhaka Bus Route Finder",
        "home_subtitle": "Find routes, check the official fare, give feedback",
        "who_are_you": "Who are you?",
        "passenger": "Passenger",
        "passenger_hint": "No login needed: find buses, check fares, give feedback",
        "admin_login": "Admin Login",
        "admin_hint": "Manage routes and view the analysis report",
        "home_footer": "{routes} routes  •  {stops} stops  •  Source: BRTA",
        "language": "Language",

        # ----- Passenger -----
        "passenger_subtitle": "Find buses, view stops, give feedback",
        "tab_search": "Route Search",
        "tab_stops": "Stop List",
        "tab_feedback": "Give Feedback",
        "from_where": "From",
        "to_where": "To",
        "student": "Student (half fare)",
        "search_hint": "Select From and To stops, then press Search",
        "col_code": "Code",
        "col_route": "Route",
        "col_stops": "Stops",
        "col_km": "Km",
        "col_fare": "Fare (Tk)",
        "search": "Search",
        "cheapest": "Cheapest",
        "fewest_stops": "Fewest stops",
        "found_buses": "✅ {n} bus(es) found. Green row = cheapest fare (Tk {fare})",
        "no_bus": "❌ No direct bus found",
        "select_route": "Select a route",
        "col_no": "#",
        "col_stop": "Stop",
        "col_bangla": "Bangla",
        "route_info": "🚌 Operator: {operator}     Type: {type}     Total stops: {n}",
        "route_rating": "⭐ Fare {fare}   Driver {driver}   Cleanliness {clean}   "
                        "({count} feedback)   → {label}",
        "no_feedback_yet": "No feedback yet",
        "lbl_route": "Route:",
        "lbl_from": "From:",
        "lbl_to": "To:",
        "lbl_fare_rating": "💰 Fare rating (1-5):",
        "lbl_driver_rating": "🧑‍✈️ Driver rating (1-5):",
        "lbl_clean_rating": "🧹 Cleanliness rating (1-5):",
        "lbl_paid": "Amount paid (Tk):",
        "submit_feedback": "Submit Feedback",
        "overcharged": "⚠️  Official fare is Tk {official}. You were charged Tk {over} extra!",
        "fare_ok": "✅  Official fare is Tk {official}. The fare was correct.",
        "underpaid": "ℹ️  Official fare is Tk {official}. You paid Tk {under} less.",
        "feedback_saved": "Feedback saved. Thank you!",

        # ----- Admin -----
        "login_subtitle": "Enter username and password",
        "username": "Username",
        "password": "Password",
        "login": "Login",
        "wrong_password": "Wrong username or password",
        "admin_panel": "Admin Panel",
        "admin_subtitle": "Manage routes and view reports",
        "tab_manage": "Manage Routes",
        "tab_all": "All Routes",
        "tab_report": "Report",
        "lbl_code": "Code:",
        "lbl_route_name": "Route Name:",
        "lbl_operator": "Operator:",
        "lbl_bus_type": "Bus Type:",
        "lbl_stops": "Stops:",
        "stops_hint": "One per line: Name, km   (e.g. Farmgate, 11.4)",
        "load_by_code": "Load (by code)",
        "add": "Add",
        "update": "Update",
        "delete": "Delete",
        "route_added": "Route added",
        "route_updated": "Route updated",
        "route_deleted": "Route deleted",
        "confirm_delete": "Delete route {code}?",
        "col_route_name": "Route Name",
        "col_operator": "Operator",
        "col_type": "Type",
        "refresh_report": "Refresh Report",
        "stat_routes": "Total routes",
        "stat_stops": "Total stops",
        "stat_feedback": "Feedback",
        "stat_avg_over": "Avg overcharge",

        # ----- Dialog titles -----
        "error": "Error",
        "success": "Success",
        "confirm": "Confirm",

        # ----- Validation errors -----
        "err_empty": "Fields cannot be empty",
        "err_bus_type": "Bus type must be one of: {types}",
        "err_min_stops": "At least 2 stops are required",
        "err_route_exists": "Route already exists: {code}",
        "err_no_bus": "No bus found",
        "err_no_bus_code": "No bus found: {code}",
        "err_same_stop": "From and To must be different",
        "err_unknown_stop": "No stop with this name. Please select a stop from the list",
        "err_rating": "Rating must be between {low} and {high}",
        "err_amount": "Please enter a valid amount",
        "err_stop_line": "Each stop line must be: Name, km  (e.g. Farmgate, 5.2)",
        "err_km": "km must be a number: {line}",

        # ----- Rating labels -----
        "rating_good": "Good",
        "rating_average": "Average",
        "rating_poor": "Poor",

        # ----- Report -----
        "rep_title": "===== ANALYSIS REPORT =====",
        "rep_routes": "Total routes: {n}",
        "rep_stops": "Total stops: {n}",
        "rep_feedback": "Total feedback: {n}",
        "rep_oc_head": "--- Overcharge ---",
        "rep_oc_avg": "Average overcharge: Tk {v}",
        "rep_oc_median": "Median overcharge: Tk {v}",
        "rep_oc_max": "Highest overcharge: Tk {v}",
        "rep_oc_count": "Overcharged trips: {n} / {total}",
        "rep_no_feedback": "No feedback",
        "rep_top_head": "--- Top 5 Routes (rating) ---",
        "rep_best": "Best route: {code} ({v})",
        "rep_worst": "Worst route: {code} ({v})",
        "rep_avg_head": "--- Route-wise average rating (fare / driver / cleanliness) ---",
        "rep_avg_row": "{code}: {fare} / {driver} / {clean}  ({n} feedback)",
    },

    "bn": {
        # ----- Home -----
        "app_title": "ঢাকা বাস রুট ফাইন্ডার",
        "home_subtitle": "রুট খুঁজুন, সরকারি ভাড়া জানুন, মতামত দিন",
        "who_are_you": "আপনি কে?",
        "passenger": "যাত্রী",
        "passenger_hint": "লগইন লাগবে না: বাস খুঁজুন, ভাড়া দেখুন, মতামত দিন",
        "admin_login": "অ্যাডমিন লগইন",
        "admin_hint": "রুট ম্যানেজ ও বিশ্লেষণ রিপোর্ট",
        "home_footer": "{routes}টি রুট  •  {stops}টি স্টপ  •  সূত্র: বিআরটিএ",
        "language": "ভাষা",

        # ----- Passenger -----
        "passenger_subtitle": "বাস খুঁজুন, স্টপ দেখুন, মতামত দিন",
        "tab_search": "রুট খুঁজুন",
        "tab_stops": "স্টপ তালিকা",
        "tab_feedback": "মতামত দিন",
        "from_where": "কোথা থেকে",
        "to_where": "কোথায় যাবেন",
        "student": "ছাত্র/ছাত্রী (হাফ ভাড়া)",
        "search_hint": "কোথা থেকে ও কোথায় স্টপ বেছে নিয়ে খুঁজুন চাপুন",
        "col_code": "কোড",
        "col_route": "রুট",
        "col_stops": "স্টপ",
        "col_km": "কিমি",
        "col_fare": "ভাড়া (টাকা)",
        "search": "খুঁজুন",
        "cheapest": "কম ভাড়া",
        "fewest_stops": "কম স্টপ",
        "found_buses": "✅ {n}টি বাস পাওয়া গেছে। সবুজ সারি = সবচেয়ে কম ভাড়া ({fare} টাকা)",
        "no_bus": "❌ কোনো সরাসরি বাস পাওয়া যায়নি",
        "select_route": "রুট বেছে নিন",
        "col_no": "#",
        "col_stop": "স্টপ",
        "col_bangla": "বাংলা নাম",
        "route_info": "🚌 অপারেটর: {operator}     ধরন: {type}     মোট স্টপ: {n}",
        "route_rating": "⭐ ভাড়া {fare}   চালক {driver}   পরিচ্ছন্নতা {clean}   "
                        "({count}টি মতামত)   → {label}",
        "no_feedback_yet": "এখনো কোনো মতামত নেই",
        "lbl_route": "রুট:",
        "lbl_from": "কোথা থেকে:",
        "lbl_to": "কোথায়:",
        "lbl_fare_rating": "💰 ভাড়া রেটিং (১-৫):",
        "lbl_driver_rating": "🧑‍✈️ চালক রেটিং (১-৫):",
        "lbl_clean_rating": "🧹 পরিচ্ছন্নতা রেটিং (১-৫):",
        "lbl_paid": "কত টাকা দিলেন:",
        "submit_feedback": "মতামত জমা দিন",
        "overcharged": "⚠️  সরকারি ভাড়া {official} টাকা। আপনার কাছ থেকে {over} টাকা বেশি নেওয়া হয়েছে!",
        "fare_ok": "✅  সরকারি ভাড়া {official} টাকা। ভাড়া ঠিক আছে।",
        "underpaid": "ℹ️  সরকারি ভাড়া {official} টাকা। আপনি {under} টাকা কম দিয়েছেন।",
        "feedback_saved": "মতামত সংরক্ষণ হয়েছে। ধন্যবাদ!",

        # ----- Admin -----
        "login_subtitle": "ইউজারনেম ও পাসওয়ার্ড দিন",
        "username": "ইউজারনেম",
        "password": "পাসওয়ার্ড",
        "login": "লগইন",
        "wrong_password": "ইউজারনেম বা পাসওয়ার্ড ভুল",
        "admin_panel": "অ্যাডমিন প্যানেল",
        "admin_subtitle": "রুট ম্যানেজ করুন ও রিপোর্ট দেখুন",
        "tab_manage": "রুট ম্যানেজ",
        "tab_all": "সব রুট",
        "tab_report": "রিপোর্ট",
        "lbl_code": "কোড:",
        "lbl_route_name": "রুটের নাম:",
        "lbl_operator": "অপারেটর:",
        "lbl_bus_type": "বাসের ধরন:",
        "lbl_stops": "স্টপ:",
        "stops_hint": "প্রতি লাইনে: নাম, কিমি   (যেমন: Farmgate, 11.4)",
        "load_by_code": "লোড (কোড দিয়ে)",
        "add": "যোগ করুন",
        "update": "আপডেট",
        "delete": "মুছুন",
        "route_added": "রুট যোগ হয়েছে",
        "route_updated": "রুট আপডেট হয়েছে",
        "route_deleted": "রুট মুছে ফেলা হয়েছে",
        "confirm_delete": "{code} রুটটি মুছবেন?",
        "col_route_name": "রুটের নাম",
        "col_operator": "অপারেটর",
        "col_type": "ধরন",
        "refresh_report": "রিপোর্ট রিফ্রেশ",
        "stat_routes": "মোট রুট",
        "stat_stops": "মোট স্টপ",
        "stat_feedback": "মতামত",
        "stat_avg_over": "গড় বেশি ভাড়া",

        # ----- Dialog titles -----
        "error": "ত্রুটি",
        "success": "সফল",
        "confirm": "নিশ্চিত করুন",

        # ----- Validation errors -----
        "err_empty": "কোনো ঘর খালি রাখা যাবে না",
        "err_bus_type": "বাসের ধরন হতে হবে: {types}",
        "err_min_stops": "কমপক্ষে ২টি স্টপ লাগবে",
        "err_route_exists": "রুটটি আগে থেকেই আছে: {code}",
        "err_no_bus": "কোনো বাস পাওয়া যায়নি",
        "err_no_bus_code": "কোনো বাস পাওয়া যায়নি: {code}",
        "err_same_stop": "কোথা থেকে ও কোথায় আলাদা হতে হবে",
        "err_unknown_stop": "এই নামে কোনো স্টপ নেই। তালিকা থেকে স্টপ বেছে নিন",
        "err_rating": "রেটিং {low} থেকে {high} এর মধ্যে দিন",
        "err_amount": "সঠিক টাকার পরিমাণ লিখুন",
        "err_stop_line": "প্রতিটি স্টপ লাইন হবে: নাম, কিমি  (যেমন: Farmgate, 5.2)",
        "err_km": "কিমি অবশ্যই সংখ্যা হতে হবে: {line}",

        # ----- Rating labels -----
        "rating_good": "ভালো",
        "rating_average": "মোটামুটি",
        "rating_poor": "খারাপ",

        # ----- Report -----
        "rep_title": "===== বিশ্লেষণ রিপোর্ট =====",
        "rep_routes": "মোট রুট: {n}",
        "rep_stops": "মোট স্টপ: {n}",
        "rep_feedback": "মোট মতামত: {n}",
        "rep_oc_head": "--- বেশি ভাড়া ---",
        "rep_oc_avg": "গড় বেশি ভাড়া: {v} টাকা",
        "rep_oc_median": "মিডিয়ান বেশি ভাড়া: {v} টাকা",
        "rep_oc_max": "সর্বোচ্চ বেশি ভাড়া: {v} টাকা",
        "rep_oc_count": "বেশি ভাড়া নেওয়া হয়েছে: {n} / {total} ট্রিপে",
        "rep_no_feedback": "কোনো মতামত নেই",
        "rep_top_head": "--- সেরা ৫টি রুট (রেটিং) ---",
        "rep_best": "সেরা রুট: {code} ({v})",
        "rep_worst": "সবচেয়ে খারাপ রুট: {code} ({v})",
        "rep_avg_head": "--- রুটভিত্তিক গড় রেটিং (ভাড়া / চালক / পরিচ্ছন্নতা) ---",
        "rep_avg_row": "{code}: {fare} / {driver} / {clean}  ({n}টি মতামত)",
    },
}


def set_language(lang):
    global _current
    if lang in LANGUAGES:
        _current = lang


def get_language():
    return _current


def t(key, **values):
    """Text for `key` in the current language (falls back to English)."""
    text = STRINGS[_current].get(key) or STRINGS["en"].get(key, key)
    return text.format(**values) if values else text
