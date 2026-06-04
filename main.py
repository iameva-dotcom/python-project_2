"""
Projekt: Bulls & Cows
Kurz: Datový analytik s Pythonem
Autor: Eva Malaníková
E-mail: malanikova.evca@gmail.com
"""
import random
oddelovac = "-" * 40
print(f"""Hi there! 
{oddelovac}
I've generated a random 4 digit number for you.
Let's play a bulls and cows game.
{oddelovac}""")

#funkce pro vytvoření tajného čísla 
def vytvor_tajne_cislo():
    prvni_cislo = random.choice("123456789") #nesmí začínat nulou
    vsechny = list("0123456789")             #na ostatních pozicích nula může být
    vsechny.remove(prvni_cislo)
    zbytek = random.sample(vsechny, 3)
    tajne_cislo = prvni_cislo + "".join(zbytek)
    return tajne_cislo

#funkce pro ověření zadaného čísla
def ziskej_validni_pokus():
    pokus = input("Enter a number: ")
    # opakuj, dokud není vstup validní
    while not (len(pokus) == 4 and pokus.isdigit() and pokus[0] != "0" and len(set(pokus)) == 4):
        pokus = input("Invalid input! Enter a 4-digit number without repeating digits, not starting with 0: ")
    return pokus

#funkce pro vyhodnocení tipu - počítání bulls a cows
def vyhodnot_tip(tajne_cislo, pokus):
    bulls = 0
    cows = 0
    for i in range(4):
        if pokus[i] == tajne_cislo[i]:
            bulls += 1
        elif pokus[i] in tajne_cislo:
            cows += 1
    return bulls, cows

 #funkce pro rozlišení množného čísla
def rozlis_mnozne_cislo(pocet, slovo):
    if pocet == 1:
        return slovo
    else: 
        return slovo + "s"
    
tajne_cislo = vytvor_tajne_cislo()

pokusy = 0

while True:
    tip = ziskej_validni_pokus()
    pokusy += 1

    bulls, cows = vyhodnot_tip(tajne_cislo, tip)

    # tady použijeme funkci pro jednotné/množné číslo
    print(f"{bulls} {rozlis_mnozne_cislo(bulls, 'bull')}, {cows} {rozlis_mnozne_cislo(cows, 'cow')}")
    print(oddelovac)
    
    if bulls == 4:
        print(f"Correct! You've guessed it in {pokusy} {rozlis_mnozne_cislo(pokusy, 'attempt')}.")
        break