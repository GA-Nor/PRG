#By storing the class in its own file (module), the code in our main script is cleaner and more managable.
class Student:
    
    # Class variable: shared by all Student objects.
    #counter = 0
    
    # ----Constructor ------ (initialises each new Student object)
    def __init__(self, name, lastname, scores):
        # Instance variables: each student has their own details.
        self.name = name
        self.lastname = lastname
        self.scores = scores
        self.highest_score = max(scores)
    
        
    def print_info(self):
        print(self.name + " " +self.lastname)
    # ------ End of Constructor -------
    