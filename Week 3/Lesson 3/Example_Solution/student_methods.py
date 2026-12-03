"""Example solution for the Student Methods task."""


class Student:
    def __init__(self, firstname, lastname, birthday):
        self.firstname = firstname
        self.lastname = lastname
        self.gender = ""
        self.birthday = birthday
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def change_name(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname

    def change_gender(self, gender):
        gender = gender.lower()
        if gender not in ("male", "female", "other"):
            raise ValueError("Gender must be male, female or other.")
        self.gender = gender

    def change_birthday(self, birthday):
        self.birthday = birthday

    def print_info(self):
        print(f"The student's name is {self.firstname} {self.lastname}, birthday {self.birthday}.")
        print(f"Gender: {self.gender}")
        if self.gender == "male":
            print(f"His scores are {self.scores}")
        elif self.gender == "female":
            print(f"Her scores are {self.scores}")
        elif self.gender == "other":
            print(f"Their scores are {self.scores}")
        else:
            print(f"Scores: {self.scores}")


student1 = Student("Alice", "Smith", "12/05/2005")
student1.add_score(90)
student1.add_score(85)
student1.change_name("Alice", "Brown")
student1.change_birthday("13/05/2005")
student1.change_gender("female")

student2 = Student("Sam", "Green", "20/08/2004")
student2.add_score(75)
student2.add_score(88)
student2.change_gender("other")

student1.print_info()
student2.print_info()
