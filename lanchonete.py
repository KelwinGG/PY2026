print("Digite o valor do produto\n"
      "Produto 1 - Lanche \n"
      "Produto 2 - Suco\n"
      "Produto 3 - Big-Mac\n"
      "Produto 4 - Doce \n"
      "Produto 5 - Bala")

produtos = {
    1: 5.00,
    2: 3.50,
    3: 4.80,
    4: 8.90,
    5: 7.32

}
codigo = int(input("Digite o código do produto: "))
quantidade = int(input("Digite a quantidade do produto a ser comprada : "))
print(f"O valor total da compra foi R$ {produtos[codigo] * quantidade}")