from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Create database table if not exists
def init_db():
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        role TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# Home page - show jobs
@app.route("/")
def home():

    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM jobs")
    jobs = cur.fetchall()

    conn.close()

    return render_template("index.html", jobs=jobs)


# Show add job page
@app.route("/add")
def add_page():
    return render_template("add_job.html")


# Add job to database
@app.route("/add-job", methods=["POST"])
def add_job():

    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]

    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO jobs (company, role, status) VALUES (?, ?, ?)",
        (company, role, status)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Open edit page
@app.route("/edit/<int:id>")
def edit_page(id):

    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM jobs WHERE id=?", (id,))
    job = cur.fetchone()

    conn.close()

    return render_template("edit_job.html", job=job)


# Update job
@app.route("/update/<int:id>", methods=["POST"])
def update_job(id):

    company = request.form["company"]
    role = request.form["role"]
    status = request.form["status"]

    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute(
        "UPDATE jobs SET company=?, role=?, status=? WHERE id=?",
        (company, role, status, id)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Delete job
@app.route("/delete/<int:id>")
def delete_job(id):

    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM jobs WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect("/")


#if __name__ == "__main__":
    app.run(debug=True)