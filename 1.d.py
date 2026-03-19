#Escribe un programa que pida al usuario que ingrese una letra del alfabeto y determine si es una vocal o una consonante.

letra = input ("ingrese una letra: ")
if letra in ("a", "e", "i", "o", "u"): 
    print("es una vocal")
else:
    print ("es una consonante")