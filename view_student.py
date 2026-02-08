from utils import print_student

def view_students(students):
    if not students:
        print("\nNo student records found.")
        return

    print("\n================= STUDENTS LIST =================")
    for student in students:
        print_student(student)
    print("===================================================")