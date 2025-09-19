beitraege = {
    "rente": 9.3,
    "kv": 7.3,
    "zusatz": 1.5,
    "pflege": 1.8,
    "Av": 1.3,
    "lohn": 20
    }
kirche_01 = 9
kirche_02 = 8
bruttogehalt = ""

while not bruttogehalt.isdigit():
    bruttogehalt = input("Was ist Ihre Bruttogehalt? ")
    if not bruttogehalt.isdigit():
        print("Bitte geben Sie eine gültige Zahl ein.")

def kirche_calc(value):
    kirche_deduction = 0
    kirche = ""
    while kirche.upper() not in ["J", "N"]:
        kirche = input("Bezahlen Sie die Kirchesteuer? (J/N)")
        if kirche.upper() not in ["J", "N"]:
            print("Bitte geben Sie eine gültige Eingabe ein ") 
        if kirche.upper() == "N":
            kirche_deduction = 0
        elif kirche.upper() == "J":
            land = input("Wohnen Sie in Bayern oder Bden Württenberg? (J/N)")
            if land.upper() == "J":
                kirche_deduction = float(value)*kirche_02/100
            elif land.upper() == "N":
                kirche_deduction = float(value)*kirche_01/100
            else:
                print("Bitte geben Sie eine gültige Eingabe ein ")
        else:
            print("Bitte geben Sie eine gültige Eingabe ein ")
    return kirche_deduction

def deduction (value):
    total_deduction = 0
    for beitrag in beitraege.values():
        total_deduction += float(value)*beitrag/100

    kirche_str = kirche_calc(bruttogehalt)

    total_deduction += kirche_str
    return total_deduction

def berechnung():
    total_deduction = deduction(bruttogehalt)
    
    nettogehalt = float(bruttogehalt) - total_deduction
    return print("Dein Nettogehalt ist: " + str(nettogehalt))
    
berechnung()
