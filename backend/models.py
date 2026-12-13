from datetime import datetime

class Task:
    """Task model representing a task entity."""

    def __init__(self, id=None, title='', description='', due_date=None,
                 priority='Medium', status='Pending', created_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.priority = priority
        self.status = status
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self):
        """Convert task object to dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'due_date': self.due_date,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at
        }

    @staticmethod
    def from_dict(data):
        """Create a task object from dictionary."""
        return Task(
            id=data.get('id'),
            title=data.get('title', ''),
            description=data.get('description', ''),
            due_date=data.get('due_date'),
            priority=data.get('priority', 'Medium'),
            status=data.get('status', 'Pending'),
            created_at=data.get('created_at')
        )

    def validate(self):
        """Validate task data."""
        errors = []

        if not self.title or not self.title.strip():
            errors.append('Title is required')

        if len(self.title) > 200:
            errors.append('Title must be less than 200 characters')

        if self.priority not in ['Low', 'Medium', 'High']:
            errors.append('Priority must be Low, Medium, or High')

        if self.status not in ['Pending', 'Completed']:
            errors.append('Status must be Pending or Completed')

        return errors
