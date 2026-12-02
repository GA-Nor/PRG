class Student:
    
    counter = 0
    
    
    def __init__(self):    
        print("Student created")
        print("Total students:", Student.counter)
    
    def print_student_count(self):
        print("Total students:", Student.counter)   
        