import json
from datetime import datetime

FILE = "tasks.json"

# Load tasks
def load_tasks():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

# Save tasks
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Add task
def add_task(tasks):
    name = input("Task Name: ")
    subject = input("Subject: ")

    # DATE VALIDATION
    while True:
        deadline = input("Deadline (DD-MM-YYYY): ")
        try:
            datetime.strptime(deadline, "%d-%m-%Y")
            break
        except:
            print("❌ Invalid date! Please enter in DD-MM-YYYY format.")

    # PRIORITY VALIDATION
    while True:
        priority = input("Priority (High/Medium/Low): ").lower()
        if priority in ["high", "medium", "low"]:
            priority = priority.capitalize()
            break
        else:
            print("❌ Invalid priority! Enter High / Medium / Low only.")

    task = {
        "name": name,
        "subject": subject,
        "deadline": deadline,
        "priority": priority,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task Added!")

# View tasks
def view_tasks(tasks):
    print("\n -- All Tasks ---")
    if not tasks:
        print("📭 No tasks added yet!")
        return

    for i, task in enumerate(tasks):
        print("\n" + "="*30)
        print(f"📌 Task - {i+1}")
        print("="*30)
        print(f"📝 Name     : {task['name']}")
        print(f"📚 Subject  : {task['subject']}")
        print(f"📅 Deadline : {task['deadline']}")
        print(f"🔥 Priority : {task['priority']}")
        print(f"✅ Status   : {task['status']}")

# Mark completed
def mark_completed(tasks):
    if not tasks:
        print("📭 No tasks to mark!")
        return

    view_tasks(tasks)
    try:
        index = int(input("Enter task number: ")) - 1
        if index < 0 or index >= len(tasks):
            print("❌ Invalid task number!")
            return

        tasks[index]["status"] = "Completed"
        save_tasks(tasks)
        print("✅ Task Completed!")
    except:
        print("❌ Please enter a valid number!")

# Delete task
def delete_task(tasks):
    if not tasks:
        print("📭 No tasks to delete!")
        return

    view_tasks(tasks)
    try:
        index = int(input("Enter task number: ")) - 1
        if index < 0 or index >= len(tasks):
            print("❌ Invalid task number!")
            return

        tasks.pop(index)
        save_tasks(tasks)
        print("🗑️ Task Deleted!")
    except:
        print("❌ Please enter a valid number!")

# Search by subject
def search_by_subject(tasks):
    if not tasks:
        print("📭 No tasks available!")
        return

    search = input("Enter subject to search: ").lower()
    found = False

    for i, task in enumerate(tasks):
        if search in task["subject"].lower():
            print("\n" + "="*30)
            print(f"🔍 Found Task - {i+1}")
            print("="*30)
            print(f"📝 Name     : {task['name']}")
            print(f"📚 Subject  : {task['subject']}")
            print(f"📅 Deadline : {task['deadline']}")
            print(f"🔥 Priority : {task['priority']}")
            print(f"✅ Status   : {task['status']}")
            found = True

    if not found:
        print("❌ No tasks found for that subject!")

# Show overdue tasks
def show_overdue(tasks):
    if not tasks:
        print("📭 No tasks available!")
        return

    today = datetime.today().date()
    found = False

    for i, task in enumerate(tasks):
        deadline = datetime.strptime(task["deadline"], "%Y-%m-%d").date()

        if deadline < today and task["status"] == "Pending":
            print("\n" + "="*30)
            print(f"⚠️ Overdue Task - {i+1}")
            print("="*30)
            print(f"📝 Name     : {task['name']}")
            print(f"📚 Subject  : {task['subject']}")
            print(f"📅 Deadline : {task['deadline']}")
            print(f"🔥 Priority : {task['priority']}")
            print(f"✅ Status   : {task['status']}")

         
            days_late = (today - deadline).days
            print(f"⏳ Late by  : {days_late} days")
            found = True

    if not found:
        print("✅ No overdue tasks!")

# Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n📚 --- Study Planner ---")
        print("1. ➕ Add Task")
        print("2. 📋 View Tasks")
        print("3. ✅ Mark Completed")
        print("4. ❌ Delete Task")
        print("5. 🔍 Search by Subject")
        print("6. ⚠️ Show Overdue")
        print("7. 🚪 Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_by_subject(tasks)
        elif choice == "6":
            show_overdue(tasks)
        elif choice == "7":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice!")
if __name__ == "__main__":
    main()
