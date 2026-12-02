# PRORRAM PRO PRACI SE SEZNAMEM HODNOT (tydenni teploty)

#funkce pro atimeticky prumer
def prumer(seznam):
    pocet_teplot = len(seznam)  # pocet prvku seznamu
    soucet = 0
    i = 0
    while i < pocet_teplot:
        soucet += seznam[i]
        i += 1
        return soucet / pocet_teplot

teploty = [5, 5.2, 7.6, 6.5, 2.7, 0, -2.4]  # hranate zavorky definuji datovou strukturu

print(prumer(teploty))
print(prumer([5, 5.2, 7.6]))
