import math, os

a = float(input("A: "))
b = float(input("B: "))
hip = math.sqrt(math.pow(a,2) + math.pow(b,2))
print(f"La hipotenusa es: {hip}")

if(a > 0 and b > 0):
    print("Primer cuadrante")
elif (a < 0 and b > 0):
    print("Segundo cuadrante")
elif(a < 0 and b < 0):
    print("Tercer cuadrante")
elif(a > 0 and b < 0):
    print("Cuarto cuadrante")
else:
    print("Sobre un eje")

input("Presione <ENTER> para continuar")
os.system("cls")
