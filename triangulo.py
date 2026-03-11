#entrada de dados
a = float(input("DIGITE O VALOR DE A: "))
b = float(input("DIGITE O VALOR DE B: "))
c = float(input("DIGITE O VALOR DE C: "))
if ( a+ b ) > c and ( b + c )>  a  and (c + a) > b:
    print("Forma do triângulo")
    perimetro = a+b+c
    print(f"O perimetro do triangulo é: {perimetro}")
else:
    print("Forma Trápezio")
    area = ((a+b)* c)/ 2
    print(f"A area do trapazio é de {area}")

    print("Fim do pogama ")