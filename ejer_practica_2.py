"""Escribir un programa que pida al usuario un número entero positivo y muestre por
pantalla todos los números comprendidos entre el cero y el número ingresado separados
por comas. Le agregamos un detalle más: mostrar la suma de todos los números."""

num_user= int(input("Ingresa un numero positivo:"))

while numero<0:
    numero = int(input("Ingrese un número"))

print("El numero ingresado es:", numero)

suma = 0
for indice in range (0, numero+1):
    suma = suma + indice
    print(indice, end=)
