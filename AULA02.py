n = int(input("Quantos numeros voce vai digitar? "))

for i in range(n):
    numero = int(input("Digite um numero: "))
    #verificar
    if numero < 0 :
        print("Numero negativo")
    elif numero > 0 :
        print("Numero positivo")
    else:
        print("Numero Nulo")
    if numero % 2 == 0 and (numero != 0):
        print("Numero par")
    else:
        print("Numero impar")