from flask import Flask, render_template, request, redirect, session, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

DB_NAME = "database_backup.db"


# ---------- DATABASE CONNECTION ----------
def get_db():
    return sqlite3.connect(DB_NAME, timeout=10)


# ---------- HOME ----------
@app.route("/")
def home():
    return render_template("home.html")


# ---------- REGISTER ----------
@app.route("/Register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db()
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
        except sqlite3.IntegrityError:
            conn.close()
            return "Username already exists"
        
        conn.close()
        return redirect(url_for("login"))

    return render_template("Register.html")


# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT id FROM users WHERE username=? AND password=?",
            (username, password)
        )
        user = cur.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["username"] = username
            return redirect(url_for("booking"))
        else:
            return "Invalid login"

    return render_template("login.html")


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------- BOOK APPOINTMENT ----------
@app.route("/booking", methods=["GET", "POST"])
def booking():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()

    # fetch services for dropdown
    cur.execute("SELECT id, service_name FROM services")
    services = cur.fetchall()

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        service_id = request.form.get("service_id")
        date = request.form.get("date")

        # 🔴 SAFETY CHECK (THIS FIXES YOUR ERROR)
        if not service_id:
            conn.close()
            return "Please select a service"

        cur.execute("""
            INSERT INTO appointments (name, email, service_id, date, user_id)
            VALUES (?, ?, ?, ?, ?)
        """, (name, email, service_id, date, session["user_id"]))

        conn.commit()
        conn.close()

        return redirect(url_for("view"))

    conn.close()
    return render_template("booking.html", services=services)


# ---------- VIEW APPOINTMENTS ----------
@app.route("/view")
def view():
    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT 
            a.name,
            a.email,
            s.service_name,
            a.date
        FROM appointments a
        JOIN services s ON a.service_id = s.id
        WHERE a.user_id = ?
        ORDER BY a.date DESC
    """, (session["user_id"],))

    appointments = cur.fetchall()
    conn.close()

    return render_template("view.html", appointments=appointments)

# ---------- CONTACT ----------
@app.route("/contact")
def contact():
    return render_template("contact.html")

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)
