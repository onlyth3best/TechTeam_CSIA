import sqlite3
from flask import render_template, Flask

app = Flask(__name__)

#opening databate
def get_db_connection():
    conn = sqlite3.connect('SQL/TechTeam.db')
    conn.row_factory = sqlite3.Row
    return conn

# route that runs when you visit http://127.0.0.
@app.route('/')
def index():
    conn = get_db_connection()
    stuff = conn.execute('SELECT * FROM equipment').fetchall()
    conn.close()
    return render_template('index.html', equipment=stuff)