# database.py
import mysql.connector
from mysql.connector import Error

def create_connection(db_config):
    """Create a database connection"""
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_table(conn):
    """Create tasks table if it doesn't exist"""
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                status ENUM('pending', 'completed') DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        print("Table created or already exists")
    except Error as e:
        print(f"Error creating table: {e}")

def get_all_tasks(conn):
    """Get all tasks from the database"""
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        tasks = cursor.fetchall()
        return tasks
    except Error as e:
        print(f"Error fetching tasks: {e}")
        return []

def add_task(conn, title, description):
    """Add a new task to the database"""
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (title, description) VALUES (%s, %s)", 
                      (title, description))
        conn.commit()
        return cursor.lastrowid
    except Error as e:
        print(f"Error adding task: {e}")
        return None

def update_task(conn, task_id, status):
    """Update a task's status"""
    try:
        cursor = conn.cursor()
        cursor.execute("UPDATE tasks SET status = %s WHERE id = %s", 
                      (status, task_id))
        conn.commit()
    except Error as e:
        print(f"Error updating task: {e}")

def delete_task(conn, task_id):
    """Delete a task from the database"""
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
        conn.commit()
    except Error as e:
        print(f"Error deleting task: {e}")