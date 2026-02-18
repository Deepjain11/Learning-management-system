import requests
import json

BASE_URL = 'http://127.0.0.1:8001'  # Using port 8001 for this project to avoid conflict if 8000 is taken

def print_step(message):
    print(f"\n{'='*50}\n{message}\n{'='*50}")

def register(username, password, role):
    url = f"{BASE_URL}/api/users/register/"
    data = {"username": username, "password": password, "role": role, "email": f"{username}@test.com"}
    response = requests.post(url, json=data)
    print(f"Register {username}: {response.status_code}")
    if response.status_code != 201:
        print(response.text)
    return response

def login(username, password):
    url = f"{BASE_URL}/api/users/token/"
    data = {"username": username, "password": password}
    response = requests.post(url, json=data)
    print(f"Login {username}: {response.status_code}")
    if response.status_code == 200:
        return response.json()['access']
    return None

def main():
    # 1. Register Manager
    print_step("1. Registering Users")
    register("manager1", "pass1234", "manager")
    register("employee1", "pass1234", "employee")

    # 2. Login Manager
    print_step("2. Manager Login & Create Project")
    mgr_token = login("manager1", "pass1234")
    mgr_headers = {"Authorization": f"Bearer {mgr_token}"}

    # 3. Create Project
    if mgr_token:
        proj_data = {"title": "Website Redesign", "description": "Redesigning the corporate website."}
        res = requests.post(f"{BASE_URL}/api/projects/", json=proj_data, headers=mgr_headers)
        print(f"Create Project: {res.status_code}")
        if res.status_code == 201:
            project_id = res.json()['id']
            print(f"Project Created: ID {project_id}")

            # 4. Create Task and Assign to Employee
            # First need employee ID. For simplicity assuming employee1 is ID 2 (Manager is 1)
            # Or fetch users if endpoint exists. Here validation assumes IDs.
            # In a real script we might fetch users first.
            # Let's just blindly assign to ID 2 (employee1)
            task_data = {
                "project": project_id,
                "title": "Design Mockups",
                "description": "Create Figma mockups for homepage",
                "assigned_to_id": 2 
            }
            res = requests.post(f"{BASE_URL}/api/tasks/", json=task_data, headers=mgr_headers)
            print(f"Create Task: {res.status_code}")
            if res.status_code == 201:
                task_id = res.json()['id']
                print(f"Task Created: ID {task_id}")
            else:
                print(res.text)

    # 5. Employee Verification
    print_step("3. Employee Login & Complete Task")
    emp_token = login("employee1", "pass1234")
    emp_headers = {"Authorization": f"Bearer {emp_token}"}

    if emp_token:
        # View Tasks
        res = requests.get(f"{BASE_URL}/api/tasks/", headers=emp_headers)
        print(f"Fetch Tasks (Employee): {res.status_code}")
        tasks = res.json()
        print(f"Task Count: {len(tasks)}")
        if len(tasks) > 0:
            print(f"Task: {tasks[0]['title']} - Status: {tasks[0]['status']}")
            
            # Update Task
            task_id = tasks[0]['id']
            update_data = {"status": "completed"}
            res = requests.patch(f"{BASE_URL}/api/tasks/{task_id}/", json=update_data, headers=emp_headers)
            print(f"Update Task Status: {res.status_code}")
            if res.status_code == 200:
                print("Task marked as completed.")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {e}")
        print("Ensure the server is running on port 8001")
