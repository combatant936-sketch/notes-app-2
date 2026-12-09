import os
import psycopg2
from flask import Flask, request, redirect

app = Flask(__name__)

def get_db():
    return psycopg2.connect(os.environ["DATABASE_URL"])

def init_db():
    with get_db() as conn, conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS notes (id SERIAL PRIMARY KEY, body TEXT)")

@app.route("/")
def home():
    with get_db() as conn, conn.cursor() as cur:
        cur.execute("SELECT body FROM notes ORDER BY id DESC")
        items = "".join(f"<li>{r[0]}</li>" for r in cur.fetchall())
    return f"""<h1>Note Reloaded updated 2🐳</h1>
        <form method="post" action="/add">
          <input name="body"><button>Add</button>
        </form><ul>{items}</ul>"""

@app.route("/add", methods=["POST"])
def add():
    with get_db() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO notes (body) VALUES (%s)", (request.form["body"],))
    return redirect("/")

@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000,debug=True)
