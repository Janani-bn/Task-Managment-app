const API_URL = 'http://localhost:5000';

let currentFilter = 'All';
let currentSearch = '';
let editingTaskId = null;

document.addEventListener('DOMContentLoaded', () => {
    loadTasks();

    document.getElementById('task-form').addEventListener('submit', handleSubmit);
    document.getElementById('cancel-btn').addEventListener('click', cancelEdit);
    document.getElementById('search').addEventListener('input', handleSearch);

    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.addEventListener('click', handleFilter);
    });

    document.getElementById('confirm-delete').addEventListener('click', confirmDelete);
    document.getElementById('cancel-delete').addEventListener('click', closeModal);
});

async function loadTasks() {
    showLoading(true);

    try {
        let url = `${API_URL}/tasks?`;
        if (currentFilter !== 'All') {
            url += `status=${currentFilter}&`;
        }
        if (currentSearch) {
            url += `search=${encodeURIComponent(currentSearch)}`;
        }

        const response = await fetch(url);
        if (!response.ok) throw new Error('Failed to load tasks');

        const tasks = await response.json();
        displayTasks(tasks);
    } catch (error) {
        showToast('Error loading tasks', 'error');
        console.error(error);
    } finally {
        showLoading(false);
    }
}

function displayTasks(tasks) {
    const taskList = document.getElementById('task-list');
    const noTasks = document.getElementById('no-tasks');
    const taskCount = document.getElementById('task-count');

    taskCount.textContent = `${tasks.length} ${tasks.length === 1 ? 'task' : 'tasks'}`;

    if (tasks.length === 0) {
        taskList.innerHTML = '';
        noTasks.style.display = 'block';
        return;
    }

    noTasks.style.display = 'none';

    taskList.innerHTML = tasks.map(task => `
        <div class="task-item ${task.status === 'Completed' ? 'completed' : ''}" data-id="${task.id}">
            <div class="task-header">
                <div class="task-title-group">
                    <div class="task-title">${escapeHtml(task.title)}</div>
                    <div class="task-badges">
                        <span class="badge badge-priority ${task.priority}">${task.priority}</span>
                        <span class="badge badge-status ${task.status}">${task.status}</span>
                    </div>
                </div>
            </div>

            ${task.description ? `<div class="task-description">${escapeHtml(task.description)}</div>` : ''}

            <div class="task-meta">
                ${task.due_date ? `<span>📅 Due: ${formatDate(task.due_date)}</span>` : ''}
                <span>🕒 Created: ${formatDate(task.created_at)}</span>
            </div>

            <div class="task-actions">
                ${task.status === 'Pending'
                    ? `<button class="task-btn btn-complete" onclick="toggleComplete(${task.id})">✓ Complete</button>`
                    : `<button class="task-btn btn-undo" onclick="toggleComplete(${task.id})">↺ Undo</button>`
                }
                <button class="task-btn btn-edit" onclick="editTask(${task.id})">✎ Edit</button>
                <button class="task-btn btn-delete" onclick="deleteTask(${task.id})">🗑 Delete</button>
            </div>
        </div>
    `).join('');
}

async function handleSubmit(e) {
    e.preventDefault();

    const form = e.target;
    const formData = new FormData(form);
    const task = {
        title: formData.get('title'),
        description: formData.get('description'),
        due_date: formData.get('due_date') || null,
        priority: formData.get('priority'),
        status: 'Pending'
    };

    if (!task.title.trim()) {
        showToast('Title is required', 'error');
        return;
    }

    try {
        const url = editingTaskId
            ? `${API_URL}/tasks/${editingTaskId}`
            : `${API_URL}/tasks`;

        const method = editingTaskId ? 'PUT' : 'POST';

        const response = await fetch(url, {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(task)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to save task');
        }

        showToast(editingTaskId ? 'Task updated successfully' : 'Task created successfully', 'success');
        form.reset();
        cancelEdit();
        loadTasks();
    } catch (error) {
        showToast(error.message, 'error');
        console.error(error);
    }
}

async function editTask(id) {
    try {
        const response = await fetch(`${API_URL}/tasks/${id}`);
        if (!response.ok) throw new Error('Failed to load task');

        const task = await response.json();

        document.getElementById('title').value = task.title;
        document.getElementById('description').value = task.description || '';
        document.getElementById('due_date').value = task.due_date || '';
        document.getElementById('priority').value = task.priority;

        editingTaskId = id;
        document.getElementById('form-title').textContent = 'Edit Task';
        document.getElementById('submit-btn').querySelector('.btn-text').textContent = 'Update Task';
        document.getElementById('cancel-btn').style.display = 'block';

        window.scrollTo({ top: 0, behavior: 'smooth' });
    } catch (error) {
        showToast('Error loading task', 'error');
        console.error(error);
    }
}

function cancelEdit() {
    editingTaskId = null;
    document.getElementById('task-form').reset();
    document.getElementById('form-title').textContent = 'Add New Task';
    document.getElementById('submit-btn').querySelector('.btn-text').textContent = 'Add Task';
    document.getElementById('cancel-btn').style.display = 'none';
}

async function toggleComplete(id) {
    try {
        const response = await fetch(`${API_URL}/tasks/${id}/complete`, {
            method: 'PATCH'
        });

        if (!response.ok) throw new Error('Failed to toggle task status');

        const result = await response.json();
        showToast(`Task marked as ${result.status}`, 'success');
        loadTasks();
    } catch (error) {
        showToast('Error updating task', 'error');
        console.error(error);
    }
}

let taskToDelete = null;

function deleteTask(id) {
    taskToDelete = id;
    document.getElementById('delete-modal').classList.add('show');
}

async function confirmDelete() {
    if (!taskToDelete) return;

    try {
        const response = await fetch(`${API_URL}/tasks/${taskToDelete}`, {
            method: 'DELETE'
        });

        if (!response.ok) throw new Error('Failed to delete task');

        showToast('Task deleted successfully', 'success');
        closeModal();
        loadTasks();
    } catch (error) {
        showToast('Error deleting task', 'error');
        console.error(error);
    }
}

function closeModal() {
    document.getElementById('delete-modal').classList.remove('show');
    taskToDelete = null;
}

function handleFilter(e) {
    document.querySelectorAll('.filter-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    e.target.classList.add('active');
    currentFilter = e.target.dataset.status;
    loadTasks();
}

function handleSearch(e) {
    currentSearch = e.target.value;
    loadTasks();
}

function showLoading(show) {
    document.getElementById('loading').style.display = show ? 'block' : 'none';
    document.getElementById('task-list').style.display = show ? 'none' : 'block';
}

function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type}`;

    setTimeout(() => toast.classList.add('show'), 100);

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

function formatDate(dateString) {
    if (!dateString) return '';

    const date = new Date(dateString);
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return date.toLocaleDateString('en-US', options);
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

document.addEventListener('click', (e) => {
    if (e.target.id === 'delete-modal') {
        closeModal();
    }
});
