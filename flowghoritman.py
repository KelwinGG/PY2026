print("Digite a largura do retangulo ")
largura = float(input())
print("Digite a altura do retangulo")
altura = float(input())
area = largura * altura
perimetro = largura + altura + largura + altura
diagonal = largura ** 2 + altura ** 2 ** 0.5
print("A area do retangulo é de " + str(area) + " O perimetro do retangulo é de " + str(perimetro) + "  A diagonal do retangulo é de " + str(diagonal))
