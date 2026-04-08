#actividad 1
for c in range(101):
    print(c)
#actividad 2
numero = int(input("porfavor ingrese un numero entero: "))
numero = str(numero)
print ("el numero tiene", len(numero), "digitos")
#actividad 3
cant_numero = 2
suma = 0
for cont in range(1,cant_numero+1):
    print(f"ingrese numero {cont}")
    numero = int(input())
    suma += numero
print(f"la sumatoria de los numeros es de {suma}")
#actividad 4
suma = 0
while numero != 0:
    print(f"ingrese un numero entero (0 para cortar): ")
    numero = int(input())
    suma += numero
print(f"la sumatoria de los numeros es de {suma}")
#actividad 5
import random
numero_secreto = random.randint(0, 9)

intentos = 0
adivinanza = -1  
print("Adivina el número entre 0 y 9")

while adivinanza != numero_secreto:
    adivinanza = int(input("Ingresa tu número: "))
    intentos += 1
print(f"Necesitaste {intentos} intentos para acertar.")
#actividad 6
print("Números pares entre 0 y 100 en orden decreciente:")
for numero in range(100, -1, -2):
    print(numero)
#actividad 7
if numero >= 0:
    suma = 0
    for i in range(numero + 1):
        suma += i
    print(f"La suma de los números entre 0 y {numero} es: {suma}")
else:
    print("Por favor, ingresa un número entero positivo.")
#actividad 8
cantidad_numeros = 100

pares = 0
impares = 0
positivos = 0
negativos = 0

print(f"Ingresa {cantidad_numeros} números enteros:")

for i in range(cantidad_numeros):
    numero = int(input(f"Ingresa el número {i + 1}: "))

    if numero > 0:
        positivos += 1
    elif numero < 0:
        negativos += 1

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Cantidad de números pares: {pares}")
print(f"Cantidad de números impares: {impares}")
print(f"Cantidad de números positivos: {positivos}")
print(f"Cantidad de números negativos: {negativos}")
#actividad 9
cantidad_numeros = 100
suma = 0

print(f"Ingresa {cantidad_numeros} números enteros:")

for i in range(cantidad_numeros):
    numero = int(input(f"Ingresa el número {i + 1}: "))
    suma += numero

media = suma / cantidad_numeros
print(f"\nLa media de los números ingresados es: {media}")
#actividad 10
numero_absoluto = abs(numero)
numero_invertido = 0

while numero_absoluto > 0:
    digito = numero_absoluto % 10
    numero_invertido = numero_invertido * 10 + digito
    numero_absoluto //= 10

if numero < 0:
    numero_invertido = -numero_invertido

print(f"El número invertido es: {numero_invertido}")