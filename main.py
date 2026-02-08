from storage import load_students
from create_student import create_student
from view_student import view_students
from search_student import search_student
from remove_student import remove_student

def display_menu():
    print("\n================= MENU =================")
    print("1. Create Student")
    print("2. View All Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    print("========================================")


def main():
    print("Welcome to the Student Record Management System!")
    print("Loading student records from students.json... Done!")

    # load students from file
    students=load_students()
    
    while True:
        # show menu
        display_menu()

        choice = input("Enter your choice: ")

        if choice == '1':
            # add student
            create_student(students)
        elif choice == '2':
            # view students
            view_students(students)
        elif choice == '3':
            # search student
            search_student(students)
        elif choice == '4':
            # delete student
            remove_student(students)
        elif choice == '5':
            #exit
            print("Thank you for using the Student Record Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main()
        