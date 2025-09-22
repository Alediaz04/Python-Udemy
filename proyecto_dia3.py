#COnsigna
#Analizador de texto, pedir al usuario que ingrese un texto
#pedir que ingrese 3 letras a eleccion

"Paso 1: mostrar cuantas veces se encuentran en  el texto las letras que nos dio (reco: guardar una lista y ver un metodo de string)"
"Paso 2: cuantas palabras hay en total"
"Paso 3: Mostrar primera y ultima letra"
"Paso 4: mostrar palabras en orden inverso"
"Paso 5: buscar si aparece Python"

texto = input("Ingresa el texto que deseas analizar: \n").upper()
print(f"Este es tu texto ingresado: \n {texto}")
letra_one = input("Ingresa la primer letra: ").upper()
letra_two = input("Ingresa una segunda letra: ").upper()
letra_tree = input("Ingresa una tercer letra: ").upper()

#Primer parte de pedir al usuario completada
#paso 1:

result_primer = texto.count(letra_one)
result_second = texto.count(letra_two)
result_tree = texto.count(letra_tree)

print(f"En este texto la primer letra '{letra_one}' se encuentra {result_primer} de veces, la segunda letra '{letra_two}' se encuentra {result_second} de veces y por ultimo la tercer letra '{letra_tree}' se encuentra {result_tree} de veces")


#primer paso completado

#segundo paso
total_palabras = texto.split()

num_palabras = len(total_palabras)


print(f"La cantidad total de palabras es: {num_palabras}")

#paso 2 completado

#Tercer paso:

primer_letra = texto[0]     
ultima_letra = texto[-1]

print(f"La primer letra del texto es {primer_letra} y la ultima letra del texto es {ultima_letra} ")

#Cuarto paso:
list_texto = list(texto)
list_texto.reverse()

print("El texto invertido es: \n ",  "".join(list_texto))

#Quinto paso

palabra_premiun = "PYTHON"

if palabra_premiun in texto:
    print(f"La palabra {palabra_premiun} se encuentra dentro del texto")
else:
    print(f"La palabra {palabra_premiun} NO se encuentra dentro del texto")    