#Escribe un programa que lea un número entero y determine si es positivo, negativo o cero.

numero = int(input ("ingresa un numero: "))

if numero > 0:
    print("el numero es positivo")
elif numero < 0:
    print("el numero es negativo")
else:
    print ("es un cero")