import os
import zipfile

#We are creating this many files
numberOfFiles = 4;

#As before, we are storing the path to the data folder, and the archive file
lesson_folder = os.path.dirname(os.path.abspath(__file__))
data_folder = os.path.join(lesson_folder, "Data")
archive_path = os.path.join(data_folder, "myarchive.zip")


#Using a for loop to go through every number for 0, to numberOfFiles (4)
for i in range(numberOfFiles):
    #Then create the files, using the current count as part of the name
    with open(os.path.join(data_folder, f"file-{i}.txt"), "w") as f:
        #Write the file, with some text
        f.write("This is a text file")


#Creates an new zip file in the Data folder.
with zipfile.ZipFile(archive_path, "w") as archive:
    #We write to the new zip file (in this scope, referred to as archive)
    #We use the file path and file name in the write method
    
    archive.write(os.path.join(data_folder, "file-1.txt"))
    #archive.write(os.path.join(data_folder))
    
    #Alt.
    #for f in range(numberOfFiles):
         #   archive.write(os.path.join(data_folder, f"file-{f}.txt"))

# Opens an existing zip file and appends / adds files to it.
with zipfile.ZipFile(archive_path, "a") as archive:
    
    archive.write(os.path.join(data_folder, "file-3.txt"))
    
    #For every file in the archive, print info about it
    #"archive" is the zipfile object
    #.namelist() returns a list of files in the archive
    for file in archive.namelist():
        print(file)    
        #The zipfile has a zipinfo object which contains metadata about the zipfile
        info = archive.getinfo(file)
        # this metadata can then be extracted/printed
        print("File size: ", info.file_size)
        print("Compressed size: ", info.compress_size)
        print("Last modified: ", info.date_time)


#Extract all files to "extracted" folder in the "data" folder
with zipfile.ZipFile(archive_path, "r") as archive:
    archive.extractall(data_folder+"/extracted")
    for f in archive.namelist():
        print(f+" extracted")
    
