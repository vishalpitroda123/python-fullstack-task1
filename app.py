from flask import Flask, render_template, request, redirect, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "mysecretkey123"

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()

    if request.method == "POST":
        name = request.form["name"].title().strip()
        email = request.form["email"].strip().lower()

        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if user:
            flash("Email already exists.", "warning")
            return redirect("/")

        conn.execute(
            "INSERT INTO users (name, email) VALUES (?,?)",
            (name,email)
        )

        flash("User Added Successfully.", "success")

        conn.commit()
        conn.close()
        return redirect("/")
    
    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    return render_template("index.html", users = users)

if __name__ == "__main__":
    app.run(debug=True)