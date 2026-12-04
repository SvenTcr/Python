class Student:

    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def is_volwassen(self):
        return self.leeftijd >= 18


# drie student-objecten
s1 = Student("Ali", 19)
s2 = Student("Sara", 20)
s3 = Student("Jan", 17)


#  objecten in een lijst
studenten = [s1, s2, s3]


# verwerk studenten met for-loop
aantal_volwassen = 0

for student in studenten:

    print("Naam:", student.naam)
    print("Leeftijd:", student.leeftijd)
    print("Volwassen:", student.is_volwassen())

    if student.is_volwassen():
        aantal_volwassen += 1

    print("----------------")


# print  totaal
print("Aantal volwassen studenten:", aantal_volwassen)