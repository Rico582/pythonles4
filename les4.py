# weer de bouwtekening
class Student:
    # __init__ draait automatisch als je een student maakt
    def __init__(self, naam, leeftijd):
        self.naam = naam          # bewaar de naam in dit object
        self.leeftijd = leeftijd  # bewaar de leeftijd in dit object

    # Een methode: de student begroet iedereen
    def begroet(self):
        print(f"Hallo, ik ben {self.naam}!")



# Elk item in de lijst is een Student-object (de "klassenlijst")
studenten = [
    Student("Ali", 19),
    Student("Sara", 17),  
    Student("Jan", 18),
]



# 's' is elke ronde een andere student: eerst Ali, dan Sara, dan Jan
for s in studenten:
    s.begroet()   # let op de haakjes (), anders gebeurt er niks


# ---------- Deel 1: tel hoeveel studenten 18+ zijn ----------
aantal_18_plus = 0   # de teller begint op 0

for s in studenten:
    if s.leeftijd >= 18:      # is deze student 18 of ouder?
        aantal_18_plus += 1   # ja: teller 1 omhoog

# Deze regel staat NIET ingesprongen, dus hij draait pas als de loop klaar is
print("Aantal studenten van 18+:", aantal_18_plus)


#  Deel 2: de gemiddelde leeftijd 
totaal_leeftijd = 0   # de som begint op 0

for s in studenten:
    totaal_leeftijd += s.leeftijd   # tel de leeftijd van deze student erbij op

# len(studenten) = hoeveel studenten er in de lijst zitten (hier 3)
gemiddelde = totaal_leeftijd / len(studenten)
print("Gemiddelde leeftijd:", gemiddelde)
