from abc import ABC, abstractmethod

#Sven Boender 2A

class Betaalmethode(ABC):
    def init(self, naam):
        self.naam = naam

    @abstractmethod
    def betaal(self, bedrag):
        pass


class PinBetaling(Betaalmethode):
    def init(self):
        super().init("Pin")

    def betaal(self, bedrag):
        return f"Gepind: €{bedrag}"


class ContantBetaling(Betaalmethode):
    def init(self):
        super().init("Contant")

    def betaal(self, bedrag):
        return f"Ontvangen: €{bedrag}"


class OnlineBetaling(Betaalmethode):
    def init(self):
        super().init("Online")

    def betaal(self, bedrag):
        return f"Verwerkt: €{bedrag}"


methodes = [
    PinBetaling(),
    ContantBetaling(),
    OnlineBetaling()
]


for methode in methodes:
    print(methode.betaal(49.95))