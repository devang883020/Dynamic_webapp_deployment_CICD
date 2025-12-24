from flask import Flask, render_template, request, redirect
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME")
    )

@app.route("/", methods=["GET", "POST"])
def index():
    db = get_db_connection()
    cursor = db.cursor()

    if request.method == "POST":
        message = request.form["message"]
        cursor.execute("INSERT INTO messages (content) VALUES (%s)", (message,))
        db.commit()
        return redirect("/")

    cursor.execute("SELECT content FROM messages ORDER BY id DESC")
    messages = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
