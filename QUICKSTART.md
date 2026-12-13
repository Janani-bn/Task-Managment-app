# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+ installed
- A modern web browser

## Setup (First Time Only)

1. **Install Dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Initialize Database**
   ```bash
   python3 backend/database.py
   ```

## Running the Application

### Option 1: Using the Start Script (Easiest)
```bash
./start_server.sh
```

### Option 2: Manual Start
```bash
source venv/bin/activate
cd backend
python3 app.py
```

The server will start on **http://localhost:5000**

## Opening the Frontend

After starting the server, open the frontend in your browser:

**Method 1: Direct File Open**
- Navigate to `frontend/index.html` in your file browser
- Double-click to open in your default browser

**Method 2: Using Python HTTP Server**
```bash
# In a new terminal
cd frontend
python3 -m http.server 8000
```
Then visit: **http://localhost:8000**

## Testing the Application

### Run Automated Tests
```bash
./run_tests.sh
```

Or manually:
```bash
source venv/bin/activate
pytest tests/test_api.py -v
```

### Manual Testing
Refer to `tests/test_cases.md` for comprehensive test scenarios.

## Using the Application

### Creating a Task
1. Fill in the task title (required)
2. Add description, due date, and priority (optional)
3. Click "Add Task"

### Managing Tasks
- **Complete**: Click ✓ Complete button
- **Edit**: Click ✎ Edit button
- **Delete**: Click 🗑 Delete button (confirmation required)

### Filtering & Search
- Use status filters: All, Pending, Completed
- Search by keyword in the search box

## API Testing with Postman

Base URL: `http://localhost:5000`

**Create Task:**
```
POST /tasks
Body: {
  "title": "Test Task",
  "description": "Description",
  "due_date": "2025-12-31",
  "priority": "High"
}
```

**Get All Tasks:**
```
GET /tasks
```

**Update Task:**
```
PUT /tasks/1
Body: { "title": "Updated", "priority": "Low", "status": "Pending" }
```

**Mark Complete:**
```
PATCH /tasks/1/complete
```

**Delete Task:**
```
DELETE /tasks/1
```

## Troubleshooting

### "Module not found" error
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "Database not found" error
```bash
python3 backend/database.py
```

### CORS error in browser
Make sure the Flask server is running on port 5000

### Port already in use
```bash
# Find and kill the process using port 5000
lsof -ti:5000 | xargs kill -9
```

## Project Structure
```
task-manager/
├── frontend/          # HTML, CSS, JavaScript
├── backend/           # Flask API
├── database/          # SQLite database
├── tests/             # Test files
├── venv/              # Python virtual environment
├── start_server.sh    # Quick start script
└── run_tests.sh       # Test runner script
```

## Next Steps

1. ✅ Create some tasks
2. ✅ Test all CRUD operations
3. ✅ Try filtering and searching
4. ✅ Test on mobile screen sizes
5. ✅ Run the automated tests
6. ✅ Check the API with Postman

## Need Help?

- Check `README.md` for detailed documentation
- Review `tests/test_cases.md` for test scenarios
- Ensure virtual environment is activated
- Verify server is running on http://localhost:5000

---

**Happy Task Managing! 📋✨**
