class Student:

    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def begroet(self):
        print(f"Hallo, ik ben {self.naam}!")


# lijst minimaal 3 studenten
studenten = [
    Student("Sven", 19),
    Student("Scott", 20),
    Student("Jimmy", 18),
]


# begroeten
print("=== Begroetingen ===")

for s in studenten:
    s.begroet()


# aantal studenten van 18 jaar of ouder
aantal_18_plus = 0

for s in studenten:
    if s.leeftijd >= 18:
        aantal_18_plus += 1

print("Aantal studenten van 18 jaar of ouder:", aantal_18_plus)


# gemiddelde leeftijd
totaal_leeftijd = 0

for s in studenten:
    totaal_leeftijd += s.leeftijd

gemiddelde = totaal_leeftijd / len(studenten)

print("Gemiddelde leeftijd:", gemiddelde)