from flask import Flask, render_template, request, redirect
import mysql.connector
import os


app = Flask(__name__)

db_config = {
    'host': os.environ.get('DB_HOST', 'db'),
    'user': os.environ.get('DB_USER', 'flask'),
    'password': os.environ.get('DB_PASSWORD', 'flaskpass'),
    'database': os.environ.get('DB_NAME', 'flaskdb')
}

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()

    if request.method == 'POST':
        note = request.form['note']
        cursor.execute("INSERT INTO notes (content) VALUES (%s)", (note,))
        conn.commit()
        return redirect('/')  # 👈 stay on the same page

    cursor.execute("SELECT * FROM notes")
    notes = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('index.html', notes=notes)
