"""
STUDENT METHODS

The Student class stores a student's name, birthday and scores.

TASK:
Add methods to the Student class that:
1. Add a score to the student's scores list.
2. Change the student's first name and last name.
3. Change the student's birthday.
4. Change the student's gender.
5. Print the student's first name, last name, birthday and all scores.


A:
Create 2 students and test each method. 
Add at least two scores before printing the student's information.

B:
When you have confirmed its working, separate the class Student into its own Student.py file.
From the Student module, import the Student class

Create 2 students, and test all methods.


HINTS:
- Use self to access the student's attributes.
- Use append() to add a score to the list.
- A birthday can be stored as text, for example "12/05/2005".
"""


class Student:
    def __init__(self, firstname, lastname, birthday):
        self.firstname = firstname # student's first name
        self.lastname = lastname # student's last name
        self.gender = "" #Male/Female/Other
        self.birthday = birthday #example "12/05/2005"
        self.scores = [] # [90, 85]
        
    def add_score(self, ???):
        
    def change_name(self, ???,???):
        
    def change_denger(???, ???)
        
    def change_birthday(???, ):
    
    def print_info(??):
    """ 
        Output:
        The students name is NAME LASTNAME, birthday BIRTHDAY.
        (if gender is male) His scores are SCORES
        (if gender is female) Her scores are SCORES
        (if gender is other) Their scores are SCORES
    """
    
    

#Create the students here, based on Student()
#Call the methods in the created students