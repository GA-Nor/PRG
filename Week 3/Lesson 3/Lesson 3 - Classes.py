"""
class Student:
    # Class variable: shared by all Student objects.
    counter = 0
    
    # ----Constructor ------ (initialises each new Student object)
    def __init__(self, name, lastname, scores):
        # Instance variables: each student has their own details.
        self.name = name
        self.lastname = lastname
        self.scores = scores
        Student.counter += 1
    
    # ------ End of Constructor -------
"""



student_name = "Alice"
student_lastname = "Smith"
student_scores = [90, 85, 72, 36]


print(f"{student_name} {student_lastname}, scores: {student_scores}")
