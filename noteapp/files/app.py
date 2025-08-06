from flask import Flask, request, render_template_string
import sqlite3
from datetime import datetime

app = Flask(__name__)
DATABASE = 'notes.db'

HTML_TEMPLATE = open('templates/index.html').read()

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        content = request.form.get('note')
        if content:
            conn = sqlite3.connect(DATABASE)
            c = conn.cursor()
            c.execute("INSERT INTO notes (content, created_at) VALUES (?, ?)", (content, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
            conn.commit()
            conn.close()
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT content, created_at FROM notes ORDER BY id DESC")
    notes = c.fetchall()
    conn.close()
    return render_template_string(HTML_TEMPLATE, notes=notes)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=80)
