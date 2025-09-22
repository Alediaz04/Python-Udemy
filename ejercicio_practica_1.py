""" Realizar un programa donde se pida por teclado tres numeros si el primero es negativo, debe realizar el producto de los tres y si no lo es, la suma. Mostrar los resultados"""

num1 = int(input("Ingrese el primer numero: "))
num2 = int(input("Ingrese el segundo numero: "))    
num3 = int(input("Ingrese el tercer numero: "))

if num1 < 0:
    resultado = num1*num2*num3

else:
    resultado = num1 + num2 + num3

print("El resultado es:", resultado)    

