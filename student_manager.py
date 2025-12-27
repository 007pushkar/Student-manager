import json
import os

# --- Configuration ---
DATA_FILE = "students_data.json"

def load_data():
    """Loads student data from the JSON file into a dictionary."""
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return {}

def save_data(data):
    """Saves the student dictionary to the JSON file."""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(data, file, indent=4)
        print("✅ Data saved successfully.")
    except IOError as e:
        print(f"❌ Error saving data: {e}")

# --- CRUD Operations ---

def add_student(data):
    print("\n--- Add New Student ---")
    
    # Generate a simple ID (incrementing based on existing count)
    # In a real app, use UUIDs. Here, we keep it simple.
    if data:
        new_id = str(max([int(k) for k in data.keys()]) + 1)
    else:
        new_id = "1"

    name = input("Enter Name: ").strip()
    try:
        age = int(input("Enter Age: "))
        marks = float(input("Enter Overall Marks (%): "))
    except ValueError:
        print("❌ Invalid input! Age and Marks must be numbers.")
        return

    subjects = input("Enter Subjects (comma separated): ").strip()

    data[new_id] = {
        "name": name,
        "age": age,
        "marks": marks,
        "subjects": subjects
    }
    
    save_data(data)
    print(f"Student {name} added with ID: {new_id}")

def view_students(data):
    print("\n--- Student Records ---")
    if not data:
        print("📂 No records found.")
        return

    # Header formatting
    print(f"{'ID':<5} {'Name':<20} {'Age':<5} {'Marks':<8} {'Subjects'}")
    print("-" * 60)
    
    for student_id, details in data.items():
        print(f"{student_id:<5} {details['name']:<20} {details['age']:<5} {details['marks']:<8} {details['subjects']}")
    print("-" * 60)

def update_student(data):
    print("\n--- Update Student ---")
    student_id = input("Enter Student ID to update: ")

    if student_id not in data:
        print("❌ Student ID not found.")
        return

    print(f"Editing user: {data[student_id]['name']}")
    print("Leave fields blank to keep current value.")

    current = data[student_id]
    
    name = input(f"Name ({current['name']}): ").strip()
    age_input = input(f"Age ({current['age']}): ").strip()
    marks_input = input(f"Marks ({current['marks']}): ").strip()
    subjects = input(f"Subjects ({current['subjects']}): ").strip()

    # Update only if user provided input
    if name: current['name'] = name
    if subjects: current['subjects'] = subjects
    
    # Handle numeric conversions for updates
    if age_input:
        try:
            current['age'] = int(age_input)
        except ValueError:
            print("⚠️ Invalid Age ignored.")
    
    if marks_input:
        try:
            current['marks'] = float(marks_input)
        except ValueError:
            print("⚠️ Invalid Marks ignored.")

    data[student_id] = current
    save_data(data)

def delete_student(data):
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ")

    if student_id in data:
        confirm = input(f"Are you sure you want to delete {data[student_id]['name']}? (y/n): ").lower()
        if confirm == 'y':
            del data[student_id]
            save_data(data)
            print("🗑️ Student deleted.")
        else:
            print("Cancelled.")
    else:
        print("❌ Student ID not found.")

# --- Main Logic ---

def main():
    data = load_data()
    
    while True:
        print("\n=== 🎓 Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ")

        if choice == '1':
            add_student(data)
        elif choice == '2':
            view_students(data)
        elif choice == '3':
            update_student(data)
        elif choice == '4':
            delete_student(data)
        elif choice == '5':
            print("Exiting... Goodbye! 👋")
            break
        else:
            print("❌ Invalid selection. Please try again.")

if __name__ == "__main__":
    main()