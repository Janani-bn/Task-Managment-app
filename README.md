# Task Manager - Full Stack Web Application

A comprehensive task management system built with Flask (Python) backend and vanilla JavaScript frontend. This application allows users to create, edit, complete, and delete tasks with a responsive and user-friendly interface.

## 🚀 Features

### Core Features
- ✅ Create tasks with title, description, due date, and priority
- 📝 View all tasks in a clean, organized list
- ✏️ Edit existing tasks
- ✓ Mark tasks as completed (and undo)
- 🗑️ Delete tasks with confirmation dialog
- 🔍 Filter tasks by status (All, Pending, Completed)
- 🔎 Search tasks by keyword in title and description
- 💾 Data persistence using SQLite database
- 📱 Fully responsive design (desktop, tablet, mobile)

### Technical Features
- Input validation on both frontend and backend
- RESTful API architecture
- CORS enabled for local development
- Error handling with user-friendly messages
- Toast notifications for actions
- Loading states for better UX
- SQL injection prevention using parameterized queries
- Clean and modern UI with smooth animations

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3 (Flexbox, Grid, Media Queries)
- Vanilla JavaScript (ES6+)
- Fetch API for HTTP requests

### Backend
- Python 3.x
- Flask 3.0.0 (Web Framework)
- Flask-CORS 4.0.0 (CORS handling)
- SQLite3 (Database)

### Testing
- pytest 7.4.3 (Backend API testing)
- Manual test cases (Frontend testing)

## 📁 Project Structure

```
task-manager/
├── frontend/
│   ├── index.html          # Main HTML page
│   ├── style.css           # Styling and responsive design
│   └── script.js           # Frontend logic and API calls
├── backend/
│   ├── app.py              # Flask application and API routes
│   ├── models.py           # Task model and validation
│   └── database.py         # Database connection and initialization
├── database/
│   └── tasks.db            # SQLite database (auto-created)
├── tests/
│   ├── test_api.py         # Automated API tests
│   └── test_cases.md       # Manual test cases
├── screenshots/            # Application screenshots
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## 🚦 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- A modern web browser (Chrome, Firefox, Safari)

### Installation

1. **Clone or download the project**
   ```bash
   cd task-manager
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database**
   ```bash
   cd backend
   python database.py
   ```

4. **Start the Flask server**
   ```bash
   python app.py
   ```
   The server will start on `http://localhost:5000`

5. **Open the frontend**
   - Open `frontend/index.html` in your web browser
   - Or use a local server:
     ```bash
     cd frontend
     python -m http.server 8000
     ```
   - Then visit `http://localhost:8000`

## 📡 API Endpoints

### Base URL: `http://localhost:5000`

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| POST | `/tasks` | Create a new task | `{title, description?, due_date?, priority?}` |
| GET | `/tasks` | Get all tasks | Query params: `?status=`, `?search=` |
| GET | `/tasks/<id>` | Get a single task | - |
| PUT | `/tasks/<id>` | Update a task | `{title, description?, due_date?, priority?, status?}` |
| PATCH | `/tasks/<id>/complete` | Toggle task completion | - |
| DELETE | `/tasks/<id>` | Delete a task | - |

### Response Status Codes
- `200` - Success
- `201` - Created
- `400` - Bad Request (validation error)
- `404` - Not Found
- `500` - Internal Server Error

### Example API Requests

**Create a Task:**
```bash
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write README and test cases",
    "due_date": "2025-02-15",
    "priority": "High"
  }'
```

**Get All Tasks:**
```bash
curl http://localhost:5000/tasks
```

**Filter Completed Tasks:**
```bash
curl http://localhost:5000/tasks?status=Completed
```

**Search Tasks:**
```bash
curl http://localhost:5000/tasks?search=documentation
```

**Update a Task:**
```bash
curl -X PUT http://localhost:5000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated title",
    "priority": "Medium",
    "status": "Pending"
  }'
```

**Mark as Complete:**
```bash
curl -X PATCH http://localhost:5000/tasks/1/complete
```

**Delete a Task:**
```bash
curl -X DELETE http://localhost:5000/tasks/1
```

## 🧪 Testing

### Automated API Tests
```bash
cd tests
pytest test_api.py -v
```

### Manual Testing
- Refer to `tests/test_cases.md` for comprehensive manual test cases
- Test all CRUD operations
- Test filtering and searching
- Test responsive design on different screen sizes
- Test data persistence

## 📱 Responsive Design

The application is fully responsive and optimized for:

- **Desktop** (> 1024px): Full layout with side-by-side elements
- **Tablet** (768px - 1024px): Adjusted layout with stacked form elements
- **Mobile** (< 768px): Single column layout, touch-friendly buttons (44px min height)

## 🔒 Security Features

- Input validation on both client and server
- Parameterized SQL queries to prevent SQL injection
- HTML escaping to prevent XSS attacks
- CORS properly configured
- Error messages don't expose sensitive information

## 🎨 UI/UX Features

- Clean and modern interface
- Color-coded priority badges (High: Red, Medium: Orange, Low: Green)
- Status indicators (Pending/Completed)
- Smooth animations and transitions
- Toast notifications for user feedback
- Loading states during API calls
- Confirmation modals for destructive actions
- Empty state messages
- Task count display

## 📝 Sample Task Data

Here are some sample tasks you can create to test the application:

```json
{
  "title": "Finish Python assignment",
  "description": "Complete questions 1 to 5",
  "due_date": "2025-02-10",
  "priority": "High"
}

{
  "title": "Submit internship report",
  "description": "Send the PDF to the mentor",
  "due_date": "2025-02-15",
  "priority": "Medium"
}

{
  "title": "Review JavaScript documentation",
  "description": "Study async/await patterns",
  "due_date": "2025-02-20",
  "priority": "Low"
}
```

## ⚠️ Common Issues and Solutions

### Issue: CORS Error
**Solution**: Make sure Flask-CORS is installed and the backend server is running.

### Issue: Database not found
**Solution**: Run `python database.py` to initialize the database.

### Issue: Page doesn't update after action
**Solution**: Check if the backend server is running and the API_URL in script.js is correct.

### Issue: 404 Not Found
**Solution**: Ensure the Flask server is running on port 5000.

### Issue: Module not found
**Solution**: Install all requirements: `pip install -r requirements.txt`

## 🚀 Future Enhancements (Optional)

- [ ] User authentication and login
- [ ] Task categories/tags
- [ ] Sorting by due date or priority
- [ ] Overdue task highlighting
- [ ] Dark mode
- [ ] Email reminders
- [ ] Task attachments
- [ ] Recurring tasks
- [ ] Task sharing and collaboration
- [ ] Export tasks to PDF/CSV

## 📚 Learning Outcomes

By building this project, you will learn:

- Full-stack web development basics
- RESTful API design and implementation
- Database design and SQL operations
- Frontend-backend communication
- Responsive web design principles
- Form validation and error handling
- State management in vanilla JavaScript
- Testing methodologies
- Git version control
- Project documentation

## 👨‍💻 Development

### Environment Variables
Create a `.env` file in the root directory (already included):
```
FLASK_ENV=development
FLASK_DEBUG=True
DATABASE_PATH=database/tasks.db
API_PORT=5000
```

### Database Schema
```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    priority TEXT DEFAULT 'Medium',
    status TEXT DEFAULT 'Pending',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## 📄 License

This project is created for educational purposes as part of an internship task.

## 🤝 Contributing

This is an educational project. Feel free to fork and modify it for your learning purposes.

## 📧 Support

For any questions or issues, please refer to the documentation or test cases provided.

---

**Built with ❤️ for learning full-stack web development**
