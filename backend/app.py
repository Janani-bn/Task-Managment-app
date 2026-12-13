from flask import Flask, request, jsonify
from flask_cors import CORS
from database import init_db, get_connection
from models import Task
import os

app = Flask(__name__)
CORS(app)

init_db()

@app.route('/tasks', methods=['POST'])
def create_task():
    """Create a new task."""
    try:
        data = request.get_json()
        task = Task.from_dict(data)

        errors = task.validate()
        if errors:
            return jsonify({'error': ', '.join(errors)}), 400

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO tasks (title, description, due_date, priority, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (task.title, task.description, task.due_date, task.priority, task.status))

        conn.commit()
        task.id = cursor.lastrowid
        conn.close()

        return jsonify(task.to_dict()), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks with optional filtering."""
    try:
        status = request.args.get('status')
        search = request.args.get('search', '').lower()

        conn = get_connection()
        cursor = conn.cursor()

        query = 'SELECT * FROM tasks WHERE 1=1'
        params = []

        if status and status != 'All':
            query += ' AND status = ?'
            params.append(status)

        if search:
            query += ' AND (LOWER(title) LIKE ? OR LOWER(description) LIKE ?)'
            params.extend([f'%{search}%', f'%{search}%'])

        query += ' ORDER BY created_at DESC'

        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()

        tasks = []
        for row in rows:
            task = Task(
                id=row['id'],
                title=row['title'],
                description=row['description'],
                due_date=row['due_date'],
                priority=row['priority'],
                status=row['status'],
                created_at=row['created_at']
            )
            tasks.append(task.to_dict())

        return jsonify(tasks), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a single task by ID."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        conn.close()

        if not row:
            return jsonify({'error': 'Task not found'}), 404

        task = Task(
            id=row['id'],
            title=row['title'],
            description=row['description'],
            due_date=row['due_date'],
            priority=row['priority'],
            status=row['status'],
            created_at=row['created_at']
        )

        return jsonify(task.to_dict()), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task."""
    try:
        data = request.get_json()
        task = Task.from_dict(data)

        errors = task.validate()
        if errors:
            return jsonify({'error': ', '.join(errors)}), 400

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Task not found'}), 404

        cursor.execute('''
            UPDATE tasks
            SET title = ?, description = ?, due_date = ?, priority = ?, status = ?
            WHERE id = ?
        ''', (task.title, task.description, task.due_date, task.priority, task.status, task_id))

        conn.commit()
        conn.close()

        task.id = task_id
        return jsonify(task.to_dict()), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>/complete', methods=['PATCH'])
def toggle_complete(task_id):
    """Toggle task completion status."""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT status FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()

        if not row:
            conn.close()
            return jsonify({'error': 'Task not found'}), 404

        new_status = 'Pending' if row['status'] == 'Completed' else 'Completed'

        cursor.execute('UPDATE tasks SET status = ? WHERE id = ?', (new_status, task_id))
        conn.commit()
        conn.close()

        return jsonify({'id': task_id, 'status': new_status}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task."""
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'Task not found'}), 404

        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
        conn.close()

        return jsonify({'message': 'Task deleted successfully'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
