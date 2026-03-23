# 📷 SnapPortal — Freelance Photographer Client Portal

A simple, functional web application that allows clients to register, log in, and submit photoshoot booking requests to a freelance photographer.

---

## 🎯 Project Purpose

This portal solves the common problem freelance photographers face: managing client inquiries and bookings over email or WhatsApp. Clients can:
- Register and log in to their own account
- Submit a photoshoot booking request (type, date, location)
- View all their past bookings and their statuses on a personal dashboard

---

## 🛠️ Technologies Used

| Layer      | Technology                          |
|------------|-------------------------------------|
| Frontend   | HTML5, Bootstrap 5, minimal CSS     |
| JavaScript | Vanilla JS + jQuery 3.7             |
| Backend    | Python, Flask 3.0                   |
| Templating | Jinja2 (built into Flask)           |
| Database   | SQLite (via Python's `sqlite3`)     |
| Version Control | Git + GitHub                  |

---

## 📁 Project Structure

```
photographer_portal/
├── app.py                  # Flask routes and database logic
├── requirements.txt        # Python dependencies
├── portal.db               # SQLite database (auto-created on first run)
├── static/
│   ├── css/
│   │   └── style.css       # Minimal custom CSS overrides
│   └── js/
│       └── script.js       # Global jQuery behaviors
└── templates/
    ├── base.html           # Base layout (navbar, flash messages, footer)
    ├── index.html          # Homepage
    ├── register.html       # Registration form
    ├── login.html          # Login form
    ├── book.html           # Booking form
    ├── dashboard.html      # Client dashboard (view bookings)
    └── success.html        # Booking confirmation page
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/photographer-portal.git
cd photographer-portal
```

### 2. Create a Virtual Environment
```bash
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Open in Browser
```
http://127.0.0.1:5000
```

The SQLite database (`portal.db`) is created automatically on the first run.

---

## 🔄 Application Workflow

```
Homepage (/)
    ↓
Register (/register) → Login (/login)
    ↓
Book a Shoot (/book) → Submit → Success (/success)
    ↓
Dashboard (/dashboard) → View all bookings
```

---

## 📌 Key Features

- **User Registration & Login** with session-based authentication
- **Client-side validation** using jQuery (empty fields, email format, password strength)
- **Server-side validation** in Flask (never trust only the frontend)
- **Booking form** with date picker, dropdown, and character-limited notes
- **Personal dashboard** showing booking history with status badges
- **Flash messages** for feedback (success, error, warning)
- **PRG Pattern** (Post/Redirect/Get) prevents duplicate form submissions on refresh
- **Responsive layout** using Bootstrap 5 grid system

---

## 🗃️ Database Schema

**clients table**
```
id, name, email, password, phone, created_at
```

**bookings table**
```
id, client_id (FK), shoot_type, shoot_date, location, message, status, submitted_at
```

---

## 🚀 Optional Deployment

To deploy on Render.com:
1. Add a `Procfile`: `web: python app.py`
2. Push to GitHub
3. Connect repo on [render.com](https://render.com)
4. Set start command to `python app.py`

---

## 👨‍💻 Author

Built as part of a web development course project demonstrating Flask, Bootstrap, jQuery, SQLite, and Git.
