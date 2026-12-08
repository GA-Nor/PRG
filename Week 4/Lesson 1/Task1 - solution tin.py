import os
 
file_path = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(file_path,"Data")
#os.chdir("C:/Users/tinboe05798/Documents/GitHub/PRG/Week 4/Lesson 1/Data")

if os.path.isfile(data_path+"/users.csv") == True:
    print("File found search started!")
else:
    print("No file found")
 
list = []
 
with open(os.path.join(data_path,"users.csv"),"r",encoding="utf-8") as file:
    for i in file:
        mod = i.strip().split(",")
        setning = f"The user {mod[1]} {mod[2]} with the username {mod[0]} last logged in {mod[3]}"
        list.append(setning)
 
utover = os.path.join(file_path,"brukerlogg.txt")
#utover = "C:/Users/tinboe05798/Desktop/brukerlogg/brukerlogg.txt"
 
with open(utover, "w", encoding="utf-8") as ut_fil:
    for linje in list:
        ut_fil.write(linje + "\n")