# Manual Test Cases and Results

## Test Environment
- **Backend**: Flask API running on http://localhost:5000
- **Frontend**: HTML/CSS/JavaScript served locally
- **Database**: SQLite (tasks.db)
- **Browser**: Chrome/Firefox/Safari

---

## Test Case 1: Create Task with Valid Data
**Test Case ID**: TC_TASK_01  
**Scenario**: Create a task with all valid fields  
**Steps**:
1. Fill in title: "Finish Python assignment"
2. Fill in description: "Complete questions 1 to 5"
3. Set due date: "2025-02-10"
4. Set priority: "High"
5. Click "Add Task" button

**Expected Result**: Task is saved and appears in the task list as Pending with correct details  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 2: Create Task with Empty Title
**Test Case ID**: TC_TASK_02  
**Scenario**: Attempt to create a task without a title  
**Steps**:
1. Leave title field empty
2. Fill in description: "Test description"
3. Click "Add Task" button

**Expected Result**: Error message "Title is required" appears, task is not saved  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 3: Create Task with Long Title
**Test Case ID**: TC_TASK_03  
**Scenario**: Create a task with a very long title (>200 characters)  
**Steps**:
1. Enter a title with more than 200 characters
2. Fill in other fields
3. Click "Add Task" button

**Expected Result**: Error message appears or title is validated  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 4: Edit Task
**Test Case ID**: TC_TASK_04  
**Scenario**: Edit an existing task  
**Steps**:
1. Click "Edit" button on any task
2. Modify the title to "Updated Task Title"
3. Change priority to "Low"
4. Click "Update Task" button

**Expected Result**: Task is updated with new values and displayed correctly  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 5: Mark Task as Completed
**Test Case ID**: TC_TASK_05  
**Scenario**: Mark a pending task as completed  
**Steps**:
1. Click "Complete" button on a pending task
2. Observe the task status

**Expected Result**: Task status changes to "Completed", title shows strikethrough, background becomes lighter  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 6: Undo Completed Task
**Test Case ID**: TC_TASK_06  
**Scenario**: Change a completed task back to pending  
**Steps**:
1. Click "Undo" button on a completed task
2. Observe the task status

**Expected Result**: Task status changes back to "Pending", strikethrough removed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 7: Delete Task with Confirmation
**Test Case ID**: TC_TASK_07  
**Scenario**: Delete a task and confirm  
**Steps**:
1. Click "Delete" button on any task
2. Confirmation modal appears
3. Click "Delete" in the modal

**Expected Result**: Task is removed from the list and database  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 8: Cancel Delete Task
**Test Case ID**: TC_TASK_08  
**Scenario**: Cancel task deletion  
**Steps**:
1. Click "Delete" button on any task
2. Confirmation modal appears
3. Click "Cancel" in the modal

**Expected Result**: Modal closes, task remains in the list  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 9: Filter Tasks by Status - All
**Test Case ID**: TC_TASK_09  
**Scenario**: View all tasks regardless of status  
**Steps**:
1. Create at least 2 tasks (1 pending, 1 completed)
2. Click "All" filter button

**Expected Result**: All tasks are displayed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 10: Filter Tasks by Status - Pending
**Test Case ID**: TC_TASK_10  
**Scenario**: View only pending tasks  
**Steps**:
1. Have both pending and completed tasks
2. Click "Pending" filter button

**Expected Result**: Only pending tasks are displayed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 11: Filter Tasks by Status - Completed
**Test Case ID**: TC_TASK_11  
**Scenario**: View only completed tasks  
**Steps**:
1. Have both pending and completed tasks
2. Click "Completed" filter button

**Expected Result**: Only completed tasks are displayed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 12: Search Tasks by Keyword
**Test Case ID**: TC_TASK_12  
**Scenario**: Search for tasks containing a specific keyword  
**Steps**:
1. Create tasks with titles: "Python homework", "JavaScript project", "Database design"
2. Enter "python" in the search box

**Expected Result**: Only tasks containing "python" in title or description are displayed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 13: Empty Task List Message
**Test Case ID**: TC_TASK_13  
**Scenario**: View message when no tasks exist  
**Steps**:
1. Delete all tasks or start with an empty database
2. View the task list

**Expected Result**: "No tasks found" message is displayed with a hint to create a task  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 14: Responsive Design - Mobile View
**Test Case ID**: TC_TASK_14  
**Scenario**: Test app on mobile screen size (< 480px)  
**Steps**:
1. Open browser developer tools
2. Set device to iPhone SE or similar
3. Navigate through all features

**Expected Result**: Layout adjusts properly, no horizontal scrolling, buttons are tappable (min 44px)  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 15: Responsive Design - Tablet View
**Test Case ID**: TC_TASK_15  
**Scenario**: Test app on tablet screen size (768px)  
**Steps**:
1. Open browser developer tools
2. Set device to iPad or similar
3. Navigate through all features

**Expected Result**: Layout adjusts appropriately for medium screens  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 16: Data Persistence After Page Refresh
**Test Case ID**: TC_TASK_16  
**Scenario**: Check if data persists after page refresh  
**Steps**:
1. Create several tasks
2. Refresh the browser page

**Expected Result**: All tasks remain and are displayed correctly  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 17: Data Persistence After Server Restart
**Test Case ID**: TC_TASK_17  
**Scenario**: Check if data persists after server restart  
**Steps**:
1. Create several tasks
2. Stop the Flask server
3. Restart the Flask server
4. Refresh the page

**Expected Result**: All tasks remain in the database and are displayed  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 18: API - POST /tasks (Valid)
**Test Case ID**: TC_API_01  
**Scenario**: Test API endpoint to create a task  
**Steps**:
1. Use Postman to send POST request to http://localhost:5000/tasks
2. Body: `{"title": "API Test Task", "priority": "High"}`

**Expected Result**: Status code 201, response contains task with generated ID  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 19: API - GET /tasks
**Test Case ID**: TC_API_02  
**Scenario**: Test API endpoint to get all tasks  
**Steps**:
1. Use Postman to send GET request to http://localhost:5000/tasks

**Expected Result**: Status code 200, response contains array of tasks  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 20: API - PUT /tasks/{id}
**Test Case ID**: TC_API_03  
**Scenario**: Test API endpoint to update a task  
**Steps**:
1. Create a task and note its ID
2. Use Postman to send PUT request to http://localhost:5000/tasks/{id}
3. Body: `{"title": "Updated Title", "priority": "Low", "status": "Pending"}`

**Expected Result**: Status code 200, response contains updated task  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 21: API - DELETE /tasks/{id}
**Test Case ID**: TC_API_04  
**Scenario**: Test API endpoint to delete a task  
**Steps**:
1. Create a task and note its ID
2. Use Postman to send DELETE request to http://localhost:5000/tasks/{id}

**Expected Result**: Status code 200, task is removed from database  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Case 22: API - GET /tasks/{id} (Not Found)
**Test Case ID**: TC_API_05  
**Scenario**: Test API with non-existent task ID  
**Steps**:
1. Use Postman to send GET request to http://localhost:5000/tasks/99999

**Expected Result**: Status code 404, error message "Task not found"  
**Actual Result**: _To be filled after testing_  
**Status**: ⬜ Pass / ⬜ Fail

---

## Test Summary

**Total Test Cases**: 22  
**Passed**: _To be filled_  
**Failed**: _To be filled_  
**Pass Rate**: _To be calculated_  

**Notes**:
- All tests should be performed in a clean test environment
- Document any bugs found during testing
- Include screenshots for failed test cases
- Test on multiple browsers (Chrome, Firefox, Safari)
- Test on actual mobile devices if possible
