# Project 2: Team Task Manager - Walkthrough

I have implemented a **Team Task Manager** separate from the Mini LMS.

## Features
- **Managers**: Create Projects, Assign Tasks, and **Approve/Reject** completed work.
- **Employees**: Submit tasks for review.
- **Workflow**: Pending -> In Progress -> Review -> Completed.

## How to Run

1.  **Start the Server**:
    Navigate to `task_manager/backend` and run:
    ```powershell
    py manage.py runserver 8001
    ```

2.  **Open the App**:
    Go to [http://127.0.0.1:8001/](http://127.0.0.1:8001/)

## User Guide

### 1. Login
- **Manager**: `manager1` / `pass1234`
- **Employee**: `employee1` / `pass1234`

### 2. Employee Workflow
- Log in as `employee1`.
- Start a task.
- Click **"Submit for Review"** when done.
- Status changes to "In Review".

### 3. Manager Workflow
- Log in as `manager1`.
- You will see tasks marked as "IN REVIEW".
- Click **"Approve"** (marks as Completed) or **"Reject"** (sends back to In Progress).
- Only approved tasks show the green "✓ Completed" label.
