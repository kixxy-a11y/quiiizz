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
            
        