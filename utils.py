def print_student(student):

    print(f"Name: {student['name']}")
    print(f"Roll: {student['roll']}")
    print(f"Email: {student['email']}")
    print(f"Department: {student['department']}")
    print()

def confirm_action(message):
    choice=input(f"{message} (y/n): ").strip().lower()
    return choice == 'y'