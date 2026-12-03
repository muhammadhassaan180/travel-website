"""
Wanderly — AICT Lab 08 (Open Ended Lab)
Multi-page travel website built with Flask, HTML and CSS.

The login / registration system is simulated with a plain in-memory
dictionary: no database and no file handling, exactly as the lab
requires. All accounts reset when the server restarts.
"""

import re
from datetime import datetime

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

app = Flask(__name__)
app.secret_key = "wanderly-lab08-demo-secret-key"

# ---------------------------------------------------------------------------
# Simulated user store (in memory only — no database, no file handling)
# ---------------------------------------------------------------------------
users = {
    "demo": {
        "full_name": "Demo Traveller",
        "email": "demo@wanderly.travel",
        "password": "demo123",
    }
}

# ---------------------------------------------------------------------------
# Website content
# ---------------------------------------------------------------------------
DESTINATIONS = [
    {
        "name": "Santorini",
        "country": "Cyclades, Greece",
        "tag": "Island escape",
        "image": "santorini.jpg",
        "blurb": "Whitewashed lanes, cobalt domes and caldera sunsets that make dinner reservations feel optional.",
    },
    {
        "name": "Kyoto",
        "country": "Kansai, Japan",
        "tag": "Slow culture",
        "image": "kyoto.jpg",
        "blurb": "Lantern-lit alleys, temple gardens and the kind of quiet that stays with you long after the flight home.",
    },
    {
        "name": "Maldives",
        "country": "Indian Ocean",
        "tag": "Overwater stay",
        "image": "maldives.jpg",
        "blurb": "Turquoise water, overwater villas and absolutely nothing on the agenda except the next swim.",
    },
]

SERVICES = [
    {
        "icon": "map",
        "title": "Tailor-made itineraries",
        "desc": "A route built around your pace, budget and the things you actually want to see — not a coach schedule.",
    },
    {
        "icon": "plane",
        "title": "Flights & stays",
        "desc": "Smart routes, comfortable hotels and the little upgrades that make a long journey feel effortless.",
    },
    {
        "icon": "group",
        "title": "Small-group tours",
        "desc": "Twelve travellers, local guides and enough free time to wander off the itinerary.",
    },
    {
        "icon": "shield",
        "title": "Travel insurance",
        "desc": "Cover for delays, lost bags and bad weather, explained in plain language before you fly.",
    },
    {
        "icon": "passport",
        "title": "Visa & documents",
        "desc": "Checklists, forms and appointment reminders so the paperwork never becomes the trip's plot twist.",
    },
    {
        "icon": "support",
        "title": "24/7 support",
        "desc": "A real person on the other end of the phone, in your time zone, for the whole journey.",
    },
]

PLANS = [
    {
        "name": "Explorer",
        "best_for": "First-time travellers",
        "duration": "5–7 days",
        "price": "499",
        "includes": "4★ stays · breakfast · city tour",
        "featured": False,
    },
    {
        "name": "Voyager",
        "best_for": "Couples & honeymoons",
        "duration": "8–12 days",
        "price": "899",
        "includes": "Boutique stays · transfers · guided experiences",
        "featured": True,
    },
    {
        "name": "Elite",
        "best_for": "Once-in-a-lifetime trips",
        "duration": "14+ days",
        "price": "1499",
        "includes": "Luxury stays · private guide · flexible dates",
        "featured": False,
    },
]

GALLERY = [
    {"image": "santorini.jpg", "title": "Oia at golden hour", "place": "Santorini, Greece", "category": "beaches", "span": "tall"},
    {"image": "kyoto.jpg", "title": "Lanterns in Gion", "place": "Kyoto, Japan", "category": "cities", "span": ""},
    {"image": "canyon.jpg", "title": "Peaks above the clouds", "place": "Zhangjiajie, China", "category": "nature", "span": "wide"},
    {"image": "paris.jpg", "title": "A grey afternoon", "place": "Paris, France", "category": "cities", "span": ""},
    {"image": "maldives.jpg", "title": "Overwater stillness", "place": "Maldives", "category": "beaches", "span": ""},
    {"image": "iceland.jpg", "title": "Fjaðrárgljúfur canyon", "place": "Iceland", "category": "nature", "span": "tall"},
    {"image": "dubai.jpg", "title": "Skyline at sunset", "place": "Dubai, UAE", "category": "cities", "span": ""},
    {"image": "bali.jpg", "title": "Temple on the water", "place": "Bali, Indonesia", "category": "beaches", "span": ""},
    {"image": "swiss.jpg", "title": "Alpine colours", "place": "Dolomites, Italy", "category": "nature", "span": "wide"},
    {"image": "tokyo.jpg", "title": "Neon nights", "place": "Tokyo, Japan", "category": "cities", "span": ""},
    {"image": "venice.jpg", "title": "Gondolas & quiet canals", "place": "Venice, Italy", "category": "cities", "span": ""},
    {"image": "hero.jpg", "title": "Sunset on the shore", "place": "Indian Ocean", "category": "beaches", "span": ""},
]

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")


# ---------------------------------------------------------------------------
# Template helpers
# ---------------------------------------------------------------------------
@app.context_processor
def inject_globals():
    """Make the signed-in user and the current year available everywhere."""
    username = session.get("user")
    return {
        "current_user": users.get(username) if username else None,
        "current_year": datetime.now().year,
    }


# ---------------------------------------------------------------------------
# Public pages
# ---------------------------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html", destinations=DESTINATIONS)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/services")
def services():
    return render_template("services.html", services=SERVICES, plans=PLANS)


@app.route("/gallery")
def gallery():
    return render_template("gallery.html", photos=GALLERY)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = {"name": "", "email": "", "message": ""}

    if request.method == "POST":
        form = {key: request.form.get(key, "").strip() for key in form}
        errors = []

        if len(form["name"]) < 2:
            errors.append("Please tell us your name (at least 2 characters).")
        if not EMAIL_RE.match(form["email"]):
            errors.append("Please enter a valid email address.")
        if len(form["message"]) < 10:
            errors.append("Your message should be at least 10 characters long.")

        if errors:
            for error in errors:
                flash(error, "danger")
        else:
            first_name = form["name"].split()[0]
            flash(
                f"Thank you, {first_name}! Your message has been received — "
                "a travel planner will reply within one business day.",
                "success",
            )
            return redirect(url_for("contact"))

    return render_template("contact.html", form=form)


# ---------------------------------------------------------------------------
# Simulated authentication
# ---------------------------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user"):
        return redirect(url_for("home"))

    username = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        record = users.get(username.lower())

        if record and record["password"] == password:
            session["user"] = username.lower()
            first_name = record["full_name"].split()[0]
            flash(
                f"Welcome back, {first_name}! Ready for your next adventure?",
                "success",
            )
            return redirect(url_for("home"))

        flash("Invalid username or password. Please try again.", "danger")

    return render_template("login.html", username=username)


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user"):
        return redirect(url_for("home"))

    form = {"full_name": "", "email": "", "username": ""}

    if request.method == "POST":
        form = {key: request.form.get(key, "").strip() for key in form}
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        errors = []

        if len(form["full_name"]) < 3:
            errors.append("Please enter your full name.")
        if not EMAIL_RE.match(form["email"]):
            errors.append("Please enter a valid email address.")
        if not USERNAME_RE.match(form["username"]):
            errors.append(
                "Username must be 3–20 characters and use only letters, "
                "numbers and underscores."
            )
        elif form["username"].lower() in users:
            errors.append("That username is already taken. Try another one.")
        if len(password) < 6:
            errors.append("Password must be at least 6 characters long.")
        elif password != confirm_password:
            errors.append("Passwords do not match.")

        if errors:
            for error in errors:
                flash(error, "danger")
        else:
            users[form["username"].lower()] = {
                "full_name": form["full_name"],
                "email": form["email"],
                "password": password,
            }
            flash(
                "Account created successfully! Please log in to start exploring.",
                "success",
            )
            return redirect(url_for("login"))

    return render_template("register.html", form=form)


@app.route("/logout")
def logout():
    if session.get("user"):
        session.pop("user", None)
        flash("You have been logged out. See you on the next trip!", "success")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
