import os

os.chdir("D:\\Learnings\\SANDBOX")

while True:
    print("-----MENU------\n1.Add Task\n2.Show tasks\n3.Delete task\n4.Exit")
    choise=int(input("Enter choise: "))

    if(choise==1):
        task=input("Write Task: ")
        with open("todo.txt","a") as f:
            f.write("\n"+task)
        print("task added successfuully!!")

    elif(choise==2):
        with open("todo.txt","r") as f:
           contnt=f.read()
        print(contnt)

    elif(choise==3):
        dt= input("Enter task to delete: ")
        with open("todo.txt","r") as f:
            con=f.read()
        list=con.splitlines()
        for task in list:
            if task==dt:
                list.remove(task)
        with open("todo.txt","w") as f:
            for task2 in list:
                f.write(task2+"\n")
        print("Task deleted")

    elif(choise==4):
        break
    else:
        print("Invalid choise")
       