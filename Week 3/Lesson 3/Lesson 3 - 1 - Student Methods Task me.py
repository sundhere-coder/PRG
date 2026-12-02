class Student:
    def __init__(self, firstname, lastname, birthday):
        self.firstname = firstname  # student's first name
        self.lastname = lastname    # student's last name
        self.gender = ""            # Male/Female/Other
        self.birthday = birthday    # example "12/05/2005"
        self.scores = []            # [90, 85]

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
        print(f"The students name is {self.firstname} {self.lastname}, birthday {self.birthday}.")
        gender_lower = self.gender.lower()
        if gender_lower == "male":
            print(f"His scores are {self.scores}")
        elif gender_lower == "female":
            print(f"Her scores are {self.scores}")
        else:
            print(f"Their scores are {self.scores}")

s1 = Student("Noah", "Berg", "12/05/2005")
s1.change_gender("Male")
s1.add_score(90)
s1.add_score(85)
s1.change_name("Noah", "Solberg")
s1.change_birthday("13/05/2005")
s1.print_info()

s2 = Student("Maja", "Lind", "24/09/2006")
s2.change_gender("Female")
s2.add_score(95)
s2.add_score(88)
s2.change_name("Maja", "Lindholm")
s2.print_info()