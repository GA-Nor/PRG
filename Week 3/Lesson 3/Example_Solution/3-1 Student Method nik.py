class Student:
    def __init__(self, firstname="", lastname="", birthday=""):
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
        self.gender = gender
       
    def change_birthday(self, birthday):
        self.birthday = birthday
   
    def print_info(self):
        print (f"the student name is {self.firstname} {self.lastname}, birthday: {self.birthday}, ")
        gender = self.gender.lower()
        if gender == "male":
            print (f"His scores is: ", self.scores )
        elif gender == "female":
            print (f"Her scores is: ", self.scores )
        else:
            print(f"Their scores is: ", self.scores )
 
 
student1 = Student("Alice", "Smith", "06.06.2010")
student1.print_info()


student1.add_score(50)
student1.change_name("Charlie", "Smith")
student1.change_gender("Male")
student1.change_birthday("05.05.2005")
student1.print_info()