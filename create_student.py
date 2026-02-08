from validate import validate_non_empty_input, validate_roll, validate_name
from storage import save_student

def create_student(students):

    # collect student name and validate
    while True:
        
        try:
            name=input("Enter student name: ")
            name=validate_non_empty_input(name, "Name")
            name= validate_name(name)

            break

        except ValueError as e:
            print(f"Error: {e}")
            print("Please enter the name again.")
        
    # collect student roll and validate
    while True:
        try:
            roll=input("Enter student roll number: ")
            roll=validate_roll(roll)

            # check for duplicate roll number
            if any(student["roll"]==roll for student in students):
                print("Roll number already exists. Please enter a unique roll number.")
                print("Please enter the roll number again.")
                continue

            break

        except ValueError as e:
            print(f"Error: {e}")
            print("Please enter the roll number again.")


    # collect email and validate
    while True:
        try:
            email=input("Enter student email: ")
            email=validate_non_empty_input(email, "Email")
            break

        except ValueError as e:
            print(f"Error: {e}")
            print("Please enter the email again.")

    # collect student department and validate
    while True:
        try:
            department=input("Enter student department: ")
            department=validate_non_empty_input(department, "Department")
            break

        except ValueError as e:
            print(f"Error: {e}")
            print("Please enter the department again.")

    
    # add student to list
    students.append({
        "name": name,
        "roll": roll,
        "email": email,
        "department": department
    })

    # save student
    save_student(students)
    print("\nStudent created successfully!")




