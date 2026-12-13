import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))

from app import app
from database import init_db, get_connection

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        init_db()
        yield client

def test_create_task_valid(client):
    """Test creating a task with valid data"""
    response = client.post('/tasks', json={
        'title': 'Test Task',
        'description': 'Test Description',
        'priority': 'High',
        'due_date': '2025-12-31'
    })
    assert response.status_code == 201
    data = response.get_json()
    assert data['title'] == 'Test Task'
    assert data['status'] == 'Pending'

def test_create_task_empty_title(client):
    """Test creating a task with empty title"""
    response = client.post('/tasks', json={
        'title': '',
        'description': 'Test Description'
    })
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_get_all_tasks(client):
    """Test getting all tasks"""
    client.post('/tasks', json={'title': 'Task 1', 'priority': 'High'})
    client.post('/tasks', json={'title': 'Task 2', 'priority': 'Low'})

    response = client.get('/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 2

def test_get_single_task(client):
    """Test getting a single task"""
    create_response = client.post('/tasks', json={'title': 'Single Task'})
    task_id = create_response.get_json()['id']

    response = client.get(f'/tasks/{task_id}')
    assert response.status_code == 200
    data = response.get_json()
    assert data['title'] == 'Single Task'

def test_get_nonexistent_task(client):
    """Test getting a task that doesn't exist"""
    response = client.get('/tasks/99999')
    assert response.status_code == 404

def test_update_task(client):
    """Test updating a task"""
    create_response = client.post('/tasks', json={'title': 'Original Title'})
    task_id = create_response.get_json()['id']

    response = client.put(f'/tasks/{task_id}', json={
        'title': 'Updated Title',
        'description': 'Updated Description',
        'priority': 'Medium',
        'status': 'Pending'
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data['title'] == 'Updated Title'

def test_toggle_complete(client):
    """Test marking a task as complete"""
    create_response = client.post('/tasks', json={'title': 'Task to Complete'})
    task_id = create_response.get_json()['id']

    response = client.patch(f'/tasks/{task_id}/complete')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'Completed'

    response = client.patch(f'/tasks/{task_id}/complete')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'Pending'

def test_delete_task(client):
    """Test deleting a task"""
    create_response = client.post('/tasks', json={'title': 'Task to Delete'})
    task_id = create_response.get_json()['id']

    response = client.delete(f'/tasks/{task_id}')
    assert response.status_code == 200

    get_response = client.get(f'/tasks/{task_id}')
    assert get_response.status_code == 404

def test_filter_by_status(client):
    """Test filtering tasks by status"""
    client.post('/tasks', json={'title': 'Pending Task'})
    create_response = client.post('/tasks', json={'title': 'Task to Complete'})
    task_id = create_response.get_json()['id']
    client.patch(f'/tasks/{task_id}/complete')

    response = client.get('/tasks?status=Completed')
    assert response.status_code == 200
    data = response.get_json()
    assert all(task['status'] == 'Completed' for task in data)

def test_search_tasks(client):
    """Test searching tasks"""
    client.post('/tasks', json={'title': 'Python Assignment', 'description': 'Complete Python exercises'})
    client.post('/tasks', json={'title': 'JavaScript Project', 'description': 'Build a web app'})

    response = client.get('/tasks?search=python')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) >= 1
    assert any('python' in task['title'].lower() or 'python' in (task['description'] or '').lower() for task in data)

def test_invalid_priority(client):
    """Test creating a task with invalid priority"""
    response = client.post('/tasks', json={
        'title': 'Test Task',
        'priority': 'Invalid'
    })
    assert response.status_code == 400
