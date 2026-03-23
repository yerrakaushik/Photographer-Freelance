from flask import Flask, render_template, request, redirect, session, flash, url_for
from datetime import datetime

app = Flask(__name__)
app.secret_key = "photographer_portal_secret_key_2024"

# In-memory mock storage (no database)
mock_bookings = []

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

        mock_bookings.append({
            "id": len(mock_bookings) + 1,
            "shoot_type": shoot_type,
            "shoot_date": shoot_date,
            "location": location,
            "message": message,
            "status": "Pending",
            "submitted_at": datetime.now().strftime("%Y-%m-%d")
        })
        return redirect("/success")

    return render_template("book.html")

@app.route("/success")
def success():
    if "client_id" not in session:
        return redirect("/")
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
