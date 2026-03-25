from flask import Flask, render_template, request, redirect, session, flash, url_for
from datetime import datetime

app = Flask(__name__)
app.secret_key = "photographer_portal_secret_key_2024"

# In-memory mock storage (no database)
mock_bookings = []

photographers = [
    {
        "id": 1,
        "name": "Alex Jenkins",
        "specialty": "Wedding & Events",
        "bio": "Capturing your special moments with a cinematic touch.",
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
        "image": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&q=80&w=400",
        "portfolio": [
            "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=600",
            "https://images.unsplash.com/photo-1497215728101-856f4ea42174?auto=format&fit=crop&q=80&w=600"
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
        session["client_name"] = name
        session["client_id"] = 1
        return redirect("/dashboard")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "client@example.com")
        session["client_name"] = email.split('@')[0].capitalize() if email else "Client"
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
    return render_template("dashboard.html", bookings=mock_bookings)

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

        mock_bookings.append({
            "id": len(mock_bookings) + 1,
            "photographer_id": photographer_id,
            "shoot_type": shoot_type,
            "shoot_date": shoot_date,
            "location": location,
            "message": message,
            "status": "Pending",
            "submitted_at": datetime.now().strftime("%Y-%m-%d")
        })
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
