#vykreslovani obrazcu z hvezdicek

def ctverec(strana):
    radek = 0
    while radek < strana:
        print("*" * strana)
        radek += 1

def ctverec_duty(strana):
    radek = 0
    while radek < strana:
        print("*" * strana)
        radek += 1



print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

opakovat = True
while opakovat:
    
    odpoved = input("Chceš nakreslit další obrazec? [ano / ne]")
    if odpoved != "ano":
        opakovat = False
    
