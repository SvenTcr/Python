#Sven Boender 2A

class Product:
    def __init__(self, naam, prijs, voorraad):
        self.naam = naam
        self.prijs = prijs
        self._voorraad = voorraad

    def toon_info(self):
        print(f"{self.naam} - €{self.prijs} (voorraad: {self._voorraad})")

    def is_op_voorraad(self):
        return self._voorraad > 0

    def verlaag_voorraad(self, aantal):
        if aantal <= 0:
            return False

        if self._voorraad < aantal:
            return False

        self._voorraad -= aantal
        return True


class Winkelmandje:
    def __init__(self):
        self.items = []

    def voeg_toe(self, product):
        self.items.append(product)
        print(f"Toegevoegd: {product.naam}")

    def toon_mandje(self):
        if len(self.items) == 0:
            print("Mandje is leeg")
        else:
            for product in self.items:
                print(product.naam, "- €", product.prijs)

    def totaal_prijs(self):
        totaal = 0

        for product in self.items:
            totaal += product.prijs

        return totaal


producten = [
    Product("Laptop", 899, 3),
    Product("Muis", 25, 10),
    Product("Toetsenbord", 59, 5)
]

mandje = Winkelmandje()


while True:
    print("\n--- WINKEL ---")
    print("1. Bekijken van producten")
    print("2. Toevoegen van product aan mandje")
    print("3. Mandje bekijken")
    print("4. Betalen")
    print("0. En stoppen")

    keuze = input("Kies: ")

    if keuze == "1":
        for index, product in enumerate(producten):
            print(index + 1, end=". ")
            product.toon_info()

    elif keuze == "2":
        for index, product in enumerate(producten):
            print(index + 1, product.naam, "- €", product.prijs)

        nummer = int(input("Kies een productnummer: "))

        if nummer >= 1 and nummer <= len(producten):
            product = producten[nummer - 1]

            if product.is_op_voorraad():
                mandje.voeg_toe(product)
            else:
                print("Product is niet op voorraad")
        else:
            print("Ongeldig productnummer")

    elif keuze == "3":
        mandje.toon_mandje()
        print("Totaal: €", mandje.totaal_prijs())

    elif keuze == "4":
        if len(mandje.items) == 0:
            print("Je mandje is helemaal leeg")
        else:
            alles_ok = True

            for product in mandje.items:
                if not product.is_op_voorraad():
                    alles_ok = False

            if alles_ok:
                for product in mandje.items:
                    product.verlaag_voorraad(1)

                print("Bedankt! Je hebt betaald: €", mandje.totaal_prijs())
                mandje.items = []
            else:
                print("Te weinig voorraad")

    elif keuze == "0":
        print("Programma gestopt")
        break

    else:
        print("Ongeldig")