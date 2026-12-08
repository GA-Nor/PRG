"""
FILES AND PATHS

#Summary of methods used in this lesson, along with a description:
os.path.abspath # get full path
os.path.dirname # get folder
os.path.join # combine paths
os.getcwd # current dir
os.path.isfile # check file exists
os.path.exists # check path exists
os.mkdir # make folder

File options (not using all of them):
open(file, "r") # read file
open(file, "r+") # read and write file, when you want to replace data in a file

open(file, "w") # write file, overwrites if exists
open(file, "x") # create file if not exists
open(file, "a") # append to file, if the file doesnt exist, it will be created


What we are doing:
- Get script folder, lesson folder and data folder
- Read a csv from the data folder, storing the data in a Collection
- Write a report to the output folder
"""
import os

# using os.path.abspath(__file__) returns the path to the current script file
print("Scripts path: ", os.path.abspath(__file__))

#We can combine this with os.path.dirname to get the folder containing the script.
lesson_folder = os.path.dirname(os.path.abspath(__file__))
print("Script folder:", lesson_folder)

# The current working directory may be different from the script's folder
print("Current working directory:", os.getcwd())

# storing our data folder in a variable
data_dir = os.path.join(lesson_folder, "Data")


# ----- Input data ------
#Create an empty list to hold lines read from the csv
lines_from_file = []

# read users.csv from the data folder
# .join combines folder and file name into a path, insted of writing it manually: "Data/users.csv"
with open(os.path.join(data_dir, "users.csv"), "r", encoding="utf-8") as file:
    for line in file:
        l = line.strip().split(",")
        lines_from_file.append(l)
        print(l)

#aberg,Ana,Berg,2026-12-01
# l = [aberg,Ana,Berg,2026-12-01]


#create a folder that will contain our text file
# We check if the output folder exists, and create it if it doesn't.
output_dir = os.path.join(lesson_folder, "Output")
if not os.path.exists(output_dir):
    os.mkdir(output_dir)


# The output path for our text file
output_file = os.path.join(output_dir, "login_report.txt")



# ----- Output data ------
# write the lines in our linesFromFile to the file
# "w" creates a file if it doesnt exist, overwrites if it does
# "x" creates only if not exists
# "a" appends to the file, keeps existing content, creates if not exists

if os.path.exists(output_file):
    with open(output_file, "a", encoding="utf-8") as file:
        for line in lines_from_file:
            file.write(",".join(line) + "\n")
else:
    with open(output_file, "w", encoding="utf-8") as file:
        for line in lines_from_file:
            file.write(",".join(line) + "\n")
"""
"""