from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            content TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    ''')
    
    cursor.execute('CREATE TABLE IF NOT EXISTS timetable (id INTEGER PRIMARY KEY AUTOINCREMENT, time_slot TEXT NOT NULL, activity TEXT NOT NULL)')
    cursor.execute('CREATE TABLE IF NOT EXISTS weekly (id INTEGER PRIMARY KEY AUTOINCREMENT, day_of_week TEXT NOT NULL, item TEXT NOT NULL)')
    cursor.execute('CREATE TABLE IF NOT EXISTS monthly (id INTEGER PRIMARY KEY AUTOINCREMENT, month_name TEXT NOT NULL, goal TEXT NOT NULL)')
    conn.commit()
    conn.close()

def get_daily_quote():
    try:
        response = requests.get("https://zenquotes.io/api/today", timeout=5)
        if response.status_code == 200:
            data = response.json()
            return f'"{data[0]["q"]}" — {data[0]["a"]}'
    except Exception:
        pass
    return '"Simplicity is the ultimate sophistication." — Leonardo da Vinci'

@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks')
    tasks = cursor.fetchall()
    cursor.execute('SELECT * FROM timetable ORDER BY time_slot ASC')
    timetable = cursor.fetchall()
    cursor.execute('SELECT * FROM weekly')
    weekly = cursor.fetchall()
    cursor.execute('SELECT * FROM monthly')
    monthly = cursor.fetchall()
    conn.close()
    quote = get_daily_quote()
    return render_template('index.html', tasks=tasks, timetable=timetable, weekly=weekly, monthly=monthly, quote=quote)

@app.route('/add', methods=['POST'])
def add_task():
    task_content = request.form.get('content')
    if task_content:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO tasks (content) VALUES (?)', (task_content,))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT completed FROM tasks WHERE id = ?', (task_id,))
    row = cursor.fetchone()
    if row:
        new_status = 1 if row[0] == 0 else 0
        cursor.execute('UPDATE tasks SET completed = ? WHERE id = ?', (new_status, task_id))
        conn.commit()
    conn.close()
    return redirect(url_for('index'))
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/timetable/add', methods=['POST'])
def add_timetable():
    time_slot = request.form.get('time_slot')
    activity = request.form.get('activity')
    if time_slot and activity:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO timetable (time_slot, activity) VALUES (?, ?)', (time_slot, activity))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

@app.route('/timetable/delete/<int:slot_id>')
def delete_timetable(slot_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM timetable WHERE id = ?', (slot_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/weekly/add', methods=['POST'])
def add_weekly():
    day = request.form.get('day_of_week')
    item = request.form.get('item')
    if day and item:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO weekly (day_of_week, item) VALUES (?, ?)', (day, item))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

@app.route('/weekly/delete/<int:item_id>')
def delete_weekly(item_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM weekly WHERE id = ?', (item_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/monthly/add', methods=['POST'])
def add_monthly():
    month = request.form.get('month_name')
    goal = request.form.get('goal')
    if month and goal:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO monthly (month_name, goal) VALUES (?, ?)', (month, goal))
        conn.commit()
        conn.close()
    return redirect(url_for('index'))

@app.route('/monthly/delete/<int:goal_id>')
def delete_monthly(goal_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM monthly WHERE id = ?', (goal_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)