import os
import shutil
 
folderPath = os.path.dirname(os.path.abspath(__file__))
practicePath = os.path.join(folderPath, "Data/seek_practice.txt")
 
with open(practicePath, "r") as file:
    print(f"Staring Position: {file.tell()}")
   
    text = file.read()
    index1 = text.find(".")
    file.seek(0)
   
    print(f"First Line:\n{file.read(index1)}\n")
 
    file.seek(index1)
 
    index2 = text.find(".")
    file.seek(index1)
    print(index2)
 
    print(f"Second Line:{file.read(index2)}")
    print(index2)