from utils import print_student

def search_student(students):
    searchTerm= input("Enter name or roll number or email to search: ").strip().lower()

    if not searchTerm:
        print("Search term cannot be empty.")
        return
    
    results=[]

    for student in students:
        if (searchTerm in student["name"].lower() or
            searchTerm in str(student["roll"]) or
            searchTerm in student["email"].lower()):
            results.append(student)
    
   
    # results=[
    #     student for student in students
    #     if searchTerm in student["name"].lower() or
    #     searchTerm in str(student["roll"]) or
    #     searchTerm in student["email"].lower()
    # ]

    if not results:
        print("No students found.")
        return 
    
    print("\n Search Results:")
    for student in results:
        print_student(student)