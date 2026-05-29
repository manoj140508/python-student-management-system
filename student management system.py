# student management system


student = []

print("welcome to student management system")


print("1. add student")
print("2. view student")
print("3. search student")
print("4. update student")
print("5. delete student")
print("6.total students")
print("7. exit")
while True:
    option = int(input("what function do you need to do on the database (1,2,3,4,5,6): "))

    if option == 1:
        student_id = int(input("enter the student id: "))
        student_name = input("enter the student name: ")
        student_age = int(input("enter the student age: "))

        student_data = { "id": student_id,
                         "name": student_name,
                         "age": student_age, }
        student.append(student_data)
        print("student added successfully")

    elif option == 2:
        if len(student) == 0:
            print("no student available")
        else:
            for student_data in student:
                print("id:", student_data["id"])
                print("name:", student_data["name"])
                print("age:", student_data["age"])
                print()

    elif option == 3:
        search_id = int(input("enter the student id: "))
        found = False

        for student_data in student:
            if student_data["id"] == search_id:
                print("student id found")
                print("id:", student_data["id"])
                print("name:", student_data["name"])
                print("age:", student_data["age"])
                found = True
                break

        if found == False:
            print("student not found")

    elif option == 4:
        update_id = int(input("enter student id to update: "))
        found = False

        for student_data in student:
            if student_data["id"] == update_id:
                new_name = input("enter the new name: ")
                new_age = int(input("enter the new age: "))
                student_data["name"] = new_name
                student_data["age"] = new_age
                print("student updated successfully")
                found = True
                break

        if found == False:
            print("student not found")

    elif option == 5:
        delete_id = int(input("enter the id to be deleted: "))
        found = False

        for student_data in student:
            if student_data["id"] == delete_id:
                student.remove(student_data)
                print("student id:", delete_id, "deleted")
                found = True
                break

        if found == False:
            print("student id not available")

    elif option==6:
        print("total number of students:",len(student))

    elif option == 7:
        print("thank you for using student management system")
        break

    else:
        print("invalid option")
    
    
                
            
        

    
    

    
                
