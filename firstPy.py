todos = []
while True:
    print("""1. Add Task
2. Mark Task as Done
3. Remove Task 
4. Show Tasks 
5. Exit """)
    
    opt = int(input("Enter a number option: "))
    if opt == 1:
        task = input("Enter task to add: ")

        desc = input("Enter the decription: ")

        todos.append({"Task": task, "Description": desc, "Done": False})  
    elif opt == 2:
        
        for i, todo in enumerate(todos, start=1):
            print(i, todo["Task"], todo["Description"],"(Done)" if todo["Done"] else "")
 
        done = int(input("Enter the number to mark as done: "))

        if 1 <= done <= len(todos):
            todos[done - 1]["Done"] = True
            print("This task is marked as done.")
        else:
            print("The number you enter is invalid.")

    elif opt == 3:
        rem = int(input("Enter the number you want to remove: "))
        if 1 <= rem <= len(todos):
            todos.pop(rem -1)
            print("Task removed.")
        else:
            print("Invalid task number.")

    elif opt == 4:
        for x, todo in enumerate(todos, start= 1):
            status = ("Done") if todo["Done"] else "(Not Done)"
            print(x, todo["Task"], todo["Description"], status)
    
    elif opt == 5:
        print("Thanks for using this.")
        break

    else:
        print("Invalid Option enter 1 to 5.")



        
            
            
        


            
        