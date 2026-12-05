import math, os

a = float(input("A: "))
b = float(input("B: "))
hip = math.sqrt(math.pow(a,2) + math.pow(b,2))
print(f"La hipotenusa es: {hip}")
input("Presione <ENTER> para continuar")
os.system('cls')