from flask import Flask, render_template, request, redirect, session, flash, url_for
from datetime import datetime
import sqlite3

app = Flask(__name__)
app.secret_key = "photographer_portal_secret_ke y_2024"

def get_db():
    conn = sqlite3.connect("portal.db")
    conn.row_factory = sqlite3.Row
    return conn

photographers = [
    {
        "id": 1,
        "name": "Deepak V",
        "specialty": "Wedding & Events",
        "bio": "Capturing your special moments with a cinematic touch.",
        "email": "deepak.v@google.com",
        "phone": "+91 98765 43210",
        "image": "https://images.unsplash.com/photo-1554048612-b6a482bc6da8?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1511285560929-80b456fea0bc?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1519741497674-611481863552?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1532712938310-34cb3982ef74?auto=format&fit=crop&q=80&w=600"
        ]
    },
    {
        "id": 2,
        "name": "Sarah Miller",
        "specialty": "Portraits & Fashion",
        "bio": "Vibrant and aesthetic portraits for your personal brand.",
        "email": "sarah.miller@google.com",
        "phone": "+91 91234 56789",
        "image": "https://images.unsplash.com/photo-1544005313-94ddf0286df2?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1512413914562-b91176b509fd?auto=format&fit=crop&q=80&w=600"
        ]
    },
    {
        "id": 3,
        "name": "David Chen",
        "specialty": "Corporate & Commercial",
        "bio": "Professional and crisp imagery for modern businesses.",
        "email": "david.chen@google.com",
        "phone": "+91 93456 78901",
        "image": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1497215728101-856f4ea42174?auto=format&fit=crop&q=80&w=600"
        ]
    },
    {
        "id": 4,
        "name": "Elena Rodriguez",
        "specialty": "Nature & Landscape",
        "bio": "Bringing the breath of the outdoors into your home through stunning photography.",
        "email": "elena.rodriguez@google.com",
        "phone": "+91 92345 67890",
        "image": "https://images.unsplash.com/photo-1581456485147-bc45bd71433d?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&q=80&w=600"
        ]
    },
    {
        "id": 5,
        "name": "Kevin Song",
        "specialty": "Street & Urban",
        "bio": "Capturing the raw energy and stories of the city streets.",
        "email": "kevin.song@google.com",
        "phone": "+91 94567 89012",
        "image": "https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1514924013411-cbf25faa35bb?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1477322524744-0eece9e79640?auto=format&fit=crop&q=80&w=600"
        ]
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "New User")
        email = request.form.get("email", "client@example.com")
        session["client_name"] = name
        session["client_email"] = email
        session["client_phone"] = request.form.get("phone", "+91 00000 00000")
        session["client_id"] = 1
        return redirect("/dashboard")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "client@example.com")
        session["client_name"] = email.split('@')[0].capitalize() if email else "Client"
        session["client_email"] = email
        session["client_phone"] = "+91 99999 88888"
        session["client_id"] = 1
        return redirect("/dashboard")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/dashboard")
def dashboard():
    if "client_id" not in session:
        return redirect("/login")

    conn = get_db()
    bookings = conn.execute(
        "SELECT * FROM bookings WHERE client_id = ? ORDER BY id DESC",
        (session["client_id"],)
    ).fetchall()
    conn.close()
    return render_template("dashboard.html", bookings=bookings)

@app.route("/profile/edit", methods=["GET", "POST"])
def edit_profile():
    if "client_id" not in session:
        return redirect("/login")

    if request.method == "POST":
        session["client_name"] = request.form.get("name")
        session["client_email"] = request.form.get("email")
        session["client_phone"] = request.form.get("phone")
        flash("Profile updated successfully!", "success")
        return redirect("/dashboard")

    return render_template("profile_edit.html")

@app.route("/book", methods=["GET", "POST"])
def book():
    if "client_id" not in session:
        return redirect("/login")

    if request.method == "POST":
        shoot_type = request.form.get("shoot_type", "General")
        shoot_date = request.form.get("shoot_date", "TBD")
        location = request.form.get("location", "TBD")
        message = request.form.get("message", "")
        photographer_id = request.form.get("photographer_id", "")

        conn = get_db()
        conn.execute(
            """INSERT INTO bookings
               (client_id, photographer_id, shoot_type, shoot_date, location, message, status, submitted_at)
               VALUES (?, ?, ?, ?, ?, ?, 'Pending', ?)""",
            (session["client_id"], photographer_id, shoot_type, shoot_date, location, message,
             datetime.now().strftime("%Y-%m-%d"))
        )
        conn.commit()
        conn.close()
        return redirect("/success")

    return render_template("book.html", photographers=photographers, preselected_id=request.args.get("photographer_id", type=int))

@app.route("/success")
def success():
    if "client_id" not in session:
        return redirect("/")
    return render_template("success.html")

@app.route("/photographers")
def photographers_list():
    return render_template("photographers.html", photographers=photographers)

@app.route("/photographer/<int:photographer_id>")
def photographer_gallery(photographer_id):
    photographer = next((p for p in photographers if p["id"] == photographer_id), None)
    if not photographer:
        return "Photographer not found", 404
    return render_template("gallery.html", photographer=photographer)

if __name__ == "__main__":
    app.run(debug=True)