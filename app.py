from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB_PATH = "coffee.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            image TEXT,
            votes INTEGER DEFAULT 0
        )
    """)
    # Insert default coffees if table is empty
    count = conn.execute("SELECT COUNT(*) FROM coffees").fetchone()[0]
    if count == 0:
        coffees = [
            ("Ethiopian Yirgacheffe", "Bright and fruity with floral notes and a wine-like acidity.", "☕"),
            ("Sumatra Mandheling", "Earthy, full-bodied with low acidity and a syrupy texture.", "🫖"),
            ("Cold Brew Nitro", "Smooth and creamy cold brew infused with nitrogen for a velvety finish.", "🧊"),
            ("Vanilla Latte", "Espresso with steamed milk and a hint of sweet vanilla.", "🥛"),
            ("Mexican Chiapas", "Chocolatey and nutty with a balanced, mild bitterness.", "🍫"),
            ("Cold Brew", "Slow-steeped for 12 hours, ultra-smooth and naturally sweet.", "❄️"),
            ("Flat White", "Double ristretto with velvety micro-foam milk, bold and rich.", "☁️"),
            ("Caramel Macchiato", "Espresso marked with steamed milk and drizzled with caramel.", "🍮"),
        ]
        conn.executemany(
            "INSERT INTO coffees (name, description, image) VALUES (?, ?, ?)", coffees
        )
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/coffees", methods=["GET"])
def get_coffees():
    conn = get_db()
    coffees = conn.execute("SELECT * FROM coffees ORDER BY votes DESC").fetchall()
    conn.close()
    return jsonify([dict(c) for c in coffees])

@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    conn = get_db()
    current = conn.execute("SELECT votes FROM coffees WHERE id = ?", (coffee_id,)).fetchone()
    if not current:
        conn.close()
        return jsonify({"error": "Coffee not found"}), 404
    new_votes = current["votes"] + 1
    conn.execute("UPDATE coffees SET votes = ? WHERE id = ?", (new_votes, coffee_id))
    conn.commit()
    conn.close()
    return jsonify({"id": coffee_id, "votes": new_votes})

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
