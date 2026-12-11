import os
import datetime

os.chdir("D:\\Learnings\\SANDBOX")



while True:
    print("-----MENU------\n1.Write entry\n2.Read all entries\n3.Exit")
    choise=int(input("Enter choise: "))

    if(choise==1):
        Entry= input("Write Here: ")
        with open("diary.txt","a") as f:
            f.write("\n"+Entry+" ("+str(datetime.date.today())+")")
        print("done")

    elif(choise==2):
        with open("diary.txt","r") as f:
            content= f.read()
        print(content)

    elif(choise==3):
        break
    else:
        print("incorrect choise!!")
