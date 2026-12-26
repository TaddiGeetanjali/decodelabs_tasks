
import sqlite3

# Connect to database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT NOT NULL
)
""")

conn.commit()

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        cursor.execute(
            "INSERT INTO tasks (task) VALUES (?)",
            (task,)
        )
        conn.commit()
        print("Task added successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM tasks")
        tasks = cursor.fetchall()

        if tasks:
            for item in tasks:
                print(item[0], "-", item[1])
        else:
            print("No tasks found.")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

conn.close()
