class Student:
    def __init__(self, naam, leeftijd, opleiding):
        self.naam = naam
        self.leeftijd = leeftijd
        self.opleiding = opleiding

    def begroet(self):
        print(f"Hallo, ik ben {self.naam} "
              f"en ik ben {self.leeftijd} jaar.")
        print(f"Ik volg de opleiding {self.opleiding}.")


# voor eerste student
student1 = Student("Ali", 19, "Software Developer")

# voor tweede student
student2 = Student("Sara", 21, "ICT")

# voor studenten begroeten
student1.begroet()
student2.begroet()