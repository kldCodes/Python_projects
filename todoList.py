tasks=[]
print("1.Add Task\n2.View Task\n3.Delete Task\n4.Exit")
choice=int(input("\nEnter your choice : "))
while choice!=4:
    if choice==1:
        task=input("\nEnter your task : ")
        tasks.append(task.capitalize())
    elif choice==2:
        for i in range(1,len(tasks)+1):
            print(f'{i}.{tasks[i-1]}')
    elif choice==3:
        task=input("Enter task to be deleted : ")
        task=task.capitalize()
        if task in tasks:
            tasks.remove(task)
            print('Yeah!Task deleted successfully!')
        else:
            print("Task is not in the to-do-list!")
    elif choice==4:
        break
    else:
        print("You have hit a wrong choice.\nPlease enter a valid choice.\n")
    choice=int(input("\nEnter your choice : "))

print("Thank You!")