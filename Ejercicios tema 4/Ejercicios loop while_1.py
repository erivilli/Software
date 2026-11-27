# Exercici 1: Compte enrere
# Imprimeix els números del 10 a l'1 fent servir un bucle while.

numero = 10
while numero >= 1:
  print(numero)
  numero -= 1
 

# Exercici 2: Suma de números parells (while)
# Calcula la suma dels números parells entre 1 i 20 (inclosos) fent servir un bucle while.
numero = 1
suma_parells = 0
while numero <= 20:
  if numero % 2 == 0:
    suma_parells += numero
  numero += 1

# Exercici 3: Factorial d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Calcula el seu factorial fent servir un bucle while.
# El factorial d'un número enter positiu és el producte de tots els números de l'1 fins a aquest número. Per exemple, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.

numero = int(input("Introdueix un número enter positiu: "))

if numero < 0:
    print("El factorial no existeix per a números negatius.")
else:
    factorial = 1
    comptador = 1
    
    while comptador <= numero:
        factorial *= comptador  # És el mateix que: factorial = factorial * comptador
        comptador += 1          # És el mateix que: comptador = comptador + 1
        
    print(f"El factorial de {numero} ({numero}!) és: {factorial}")

# Exercici 4: Validació de contrasenya
# Demana a l'usuari que introdueixi una contrasenya.
# La contrasenya ha de tenir almenys 8 caràcters.
# Fes servir un bucle while per continuar demanant la contrasenya fins que compleixi els requisits.
# Si la contrasenya és vàlida, imprimeix "Contrasenya vàlida".

contrasenya = input("Introdueix una contrasenya (mínim 8 caràcters): ")

while len(contrasenya) < 8:
    print("Error: la contrasenya ha de tenir almenys 8 caràcters.")
    contrasenya = input("Torna a introduir la contrasenya: ")

print("Contrasenya vàlida")

# Exercici 5: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle while.

numero = float(input("Introdueix un número per veure'n la taula de multiplicar: "))

# Inicialitzem el multiplicador a 1
multiplicador = 1

print(f"\nTaula de multiplicar del {numero}:")

# Repetim mentre el multiplicador sigui menor o igual a 10
while multiplicador <= 10:
    resultat = numero * multiplicador
    print(f"{numero} x {multiplicador} = {resultat}")
    multiplicador += 1  # Passem al següent número (1, 2, 3... fins a 10)

# Exercici 6: Números primers fins a N
# Demana a l'usuari que introdueixi un número enter positiu N.
# Imprimeix tots els números primers menors o iguals que N fent servir un bucle while.
# Un número és primer si només és divisible per 1 i per ell mateix.

n = int(input("Introdueix un número enter positiu N: "))

print(f"\nNúmeros primers fins a {n}:")


actual = 2 # Els números primers comencen a partir del 2 

while actual <= n:
    divisor = 2
    primer = True

    while divisor * divisor <= actual and primer:
        if actual % divisor == 0:
          primer = False
        divisor += 1

    if primer:
        print(actual)

    actual += 1
    
# Exercici 7: Suma fins al zero
# Demana a l'usuari que introdueixi números enters.
# Ves sumant els números introduïts fins que l'usuari introdueixi el 0.
# Al final, imprimeix la suma total. El 0 només serveix per acabar i no s'ha de sumar.

suma = 0

numero = int(input("Introdueix un número enter (0 per acabar): "))

# Mentre no sigui 0, acumulem la suma i en demanem un altre
while numero != 0:
    suma += numero
    numero = int(input("Introdueix un número enter (0 per acabar): "))

print(f"La suma total és: {suma}")

# Exercici 8: Comptar les xifres d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Comptabilitza quantes xifres té fent servir un bucle while.
# Finalment, imprimeix el nombre de xifres.

numero = int(input("Introdueix un número enter positiu: "))

# Guardem el valor original per mostrar-lo al final
original = numero
comptador = 0

# Cas especial: el 0 té 1 xifra
if numero == 0:
    comptador = 1
else:
    # Dividim entre 10 (divisió entera) fins que no quedi cap xifra
    while numero > 0:
        numero = numero // 10  
        comptador += 1

print(f"El número {original} té {comptador} xifres.")

# Exercici 9: Seqüència de Fibonacci
# Demana a l'usuari quants termes de la seqüència de Fibonacci vol veure.
# Imprimeix aquest nombre de termes fent servir un bucle while.
# La seqüència comença per 0 i 1; cada terme següent és la suma dels dos anteriors.

n = int(input("Quants termes de la seqüència de Fibonacci vols veure? "))

# Inicialitzem els dos primers termes de la seqüència
a = 0
b = 1
comptador = 0

if n <= 0:
    print("Introdueix un número positiu més gran que no sigui 0")

else:
    print(f"\nPrimers {n} termes de Fibonacci:")
    while comptador < n:
        print(a)
        seguent = a + b   # Calculem el terme següent sumant els dos anteriors
        a = b             # Desplacem 'a' cap al següent valor
        b = seguent       # Actualitzem 'b' amb el nou terme calculat
        comptador += 1
# Exercici 10: Joc d'endevinar el número
# El número secret és el 7.
# Demana a l'usuari que provi d'endevinar-lo i continua demanant números amb un bucle while
# fins que l'encerti.
# Després de cada intent incorrecte, indica si el número secret és més gran o més petit.

numero_secret = 7
intent = None

while intent != numero_secret:
  intent = int(input("Endevina el número secret: "))

  if intent < numero_secret:
    print("El número secret és més gran.")
  elif intent > numero_secret:
    print("El número secret és més petit.")
  else:
    print("Felicitats! L'has encertat.")