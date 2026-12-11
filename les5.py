#Sven Boender 2A

class Student:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self._leeftijd = leeftijd

    def get_leeftijd(self):
        return self._leeftijd

    # setter validatie
    def set_leeftijd(self, nieuwe_leeftijd):
        if nieuwe_leeftijd < 0:
            print("Leeftijd mag niet negatief zijn")
            return

        if nieuwe_leeftijd > 130:
            print("Leeftijd mag niet boven 130 zijn")
            return

        self._leeftijd = nieuwe_leeftijd

    # verjaardag
    def verjaar(self):
        nieuwe_leeftijd = self.get_leeftijd() + 1
        self.set_leeftijd(nieuwe_leeftijd)


# test class
s1 = Student("Ali", 19)

print("Naam:", s1.naam)
print("Leeftijd:", s1.get_leeftijd())

# leeftijd veranderen
s1.set_leeftijd(20)
print("Nieuwe leeftijd:", s1.get_leeftijd())

# foute waarden testen
s1.set_leeftijd(-5)
s1.set_leeftijd(150)

print("Leeftijd na foute waarden:", s1.get_leeftijd())

# verjaardag 
s1.verjaar()
print("Leeftijd na verjaardag:", s1.get_leeftijd())