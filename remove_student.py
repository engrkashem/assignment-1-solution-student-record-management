from validate import validate_roll
from storage import save_student
from utils import confirm_action

def remove_student(students):
    try:
        roll = input("Enter roll number of student to remove: ")
        roll = validate_roll(roll)

        student= next((student for student in students if student["roll"] == roll), None)

        if not student:
            print("Student not found.")
            return


        if confirm_action(f"Are you sure you want to remove student {student['name']} with roll {student['roll']}?"):
            students.remove(student)
            save_student(students)
            print("Student removed successfully.")
        
    except ValueError as e:
        print(f"Error: {e}")