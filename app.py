# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from database import create_connection, create_table, get_all_tasks, add_task, update_task, delete_task

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Database configuration - UPDATE THESE VALUES FOR YOUR SETUP
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Default WAMP password is empty
    'database': 'task_manager'
}

# Initialize database on first request
with app.app_context():
    conn = create_connection(db_config)
    if conn:
        create_table(conn)
        conn.close()
    else:
        print("Failed to connect to the database")

@app.route('/')
def index():
    conn = create_connection(db_config)
    if conn:
        tasks = get_all_tasks(conn)
        conn.close()
        return render_template('index.html', tasks=tasks)
    else:
        flash('Database connection failed!', 'error')
        return render_template('index.html', tasks=[])

@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    description = request.form.get('description', '')
    
    if title:
        conn = create_connection(db_config)
        if conn:
            add_task(conn, title, description)
            conn.close()
            flash('Task added successfully!', 'success')
        else:
            flash('Database connection failed!', 'error')
    else:
        flash('Title is required!', 'error')
    
    return redirect(url_for('index'))

@app.route('/update/<int:task_id>', methods=['POST'])
def update(task_id):
    status = request.form['status']
    conn = create_connection(db_config)
    if conn:
        update_task(conn, task_id, status)
        conn.close()
        flash('Task updated successfully!', 'success')
    else:
        flash('Database connection failed!', 'error')
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete(task_id):
    conn = create_connection(db_config)
    if conn:
        delete_task(conn, task_id)
        conn.close()
        flash('Task deleted successfully!', 'success')
    else:
        flash('Database connection failed!', 'error')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)