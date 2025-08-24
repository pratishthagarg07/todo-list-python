tasks=[]
while True:
    print("Tasks:")
    print("1.View tasks")
    print("2.Add task")
    print("3.Delete task")
    print("4.Exit")
    choice=(input("Enter choice: "))
    if choice=="1":
        if not tasks:
            print("No tasks yet")
        else:
            print(" \nYour Tasks ")
            for i,task in enumerate(tasks,start=1):
                print(f"{i}. {task}")
    elif choice=="2":
        new_task=input("Enter new task: ")
        tasks.append(new_task)
        print(f" '{new_task}' Task added")
    elif choice=="3":
        if not tasks:
            print("No tasks yet")
        else:
            task_num=int(input("Enter task number: "))
            if 1<=task_num<=len(tasks):
                removed=tasks.pop(task_num-1)
                print(f"{removed} Task removed")
            else:
                print("Invalid task number")
    elif choice=="4":
        print("Existing To-Do list.Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-4")