"""Escribir un programa que pregunte al usuario una cantidad de dinero ($) a invertir, el
interés anual y el número de años, y muestre por pantalla el capital obtenido en la
inversión cada año que dura la inversión. Nota: el valor inicial de cada año depende del
capital + interés obtenido en el año anterior."""


inversion = float(input("Ingresa tu inversion inicial: $"))
interes_anual = float(input("Ingresa el interes anual (en %): "))
numero_años = int(input("Ingresa la cantidad de años que deseas invertir: "))

dinero = inversion
for año in range(1, numero_años + 1):
	dinero += dinero * (interes_anual / 100)
	print(f"Año {año}: Capital acumulado = ${dinero}")


