import random

cisla = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
cisla_bez_nuly = [1, 2, 3, 4, 5, 6, 7, 8, 9]

pocet_cislic = 4


def vygeneruj_cislo(pocet_cislic):
    """
    Vygeneruje čtyřmístné číslo, kde první číslo není nula a číslice jsou jedinečné.
    """
    prvni = random.choice(cisla_bez_nuly)
    zbytek = random.sample([n for n in cisla if n != prvni], pocet_cislic-1)
    return str(prvni) + "".join(str(x) for x in zbytek)


def platnost_pokusu_detail(pokus, pocet_cislic):
    """
    Ověří platnost pokusu = zda obsahuje pouze číslice a právě tolik, kolikamístné číslo hádá,
    zda nezačíná nulou a zda neobsahuje duplicity.
    """
    if (not pokus.isnumeric()):
        return "The value must be numeric."
    if (len(pokus) != pocet_cislic):
        return "Lenght must be " + str(pocet_cislic) + "."
    if pokus[0] == "0":
        return "The number must not begin with zero."
    if len(set(pokus)) != len(pokus):
        return "The numbers must be unique."
    return


def spocti_bulls_cows(pokus, cislo):
    """
    Ověří, kolik čísel v pokusu je na správném místě (= bulls), nebo je obsažené 
    v hádaném čísle, ale na špatném místě (= cows). 
    """
    bulls = sum(a == b for a, b in zip(pokus, cislo))
    cows = sum(c in cislo for c in pokus) - bulls
    return bulls, cows


aktivni_hra = True
bulls = 0
cows = 0
pokusy = 0

cislo = vygeneruj_cislo(pocet_cislic)

print("""
Hi there!
-----------------------------------------------
I\'ve generated a random """ + str(pocet_cislic) + """ digit number for you.
Let's play a bulls and cows game.
-----------------------------------------------
""")

while aktivni_hra:
    pokus = input("Enter a number: ")
    pokusy = pokusy + 1
    chyba = platnost_pokusu_detail(pokus, pocet_cislic)  
    if chyba: 
        print(chyba)
        print("-"*47)
        continue
    else:
        bulls, cows = spocti_bulls_cows(pokus, cislo) 
        if bulls == pocet_cislic:
            print(
            "Correct, you\'ve guessed the right number" + "\n" +
            "in " + str(pokusy) + " guesses! \n" + 
            "-"*47 + "\n" +
            "That\'s amazing!"
            )
            aktivni_hra = False
        else:
            if bulls == 1 and cows == 1: 
                print(str(bulls) + " bull, " + str(cows) + " cow.")
            elif bulls == 1 and cows != 1:
                print(str(bulls) + " bull, " + str(cows) + " cows.")
            elif bulls != 1 and cows == 1:
                print(str(bulls) + " bulls, " + str(cows) + " cow.")
            else:
                print(str(bulls) + " bulls, " + str(cows) + " cows.")
            print("-"*47)
            continue
