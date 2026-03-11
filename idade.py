#entrada de dados
dias = int(input('Digite a quantidade de dias: '))
ano = dias // 365 # processamento de dados
mes = (dias % 365) // 30
dias = (dias % 365) % 30
#saida de dados
print(f"Voçê tem : {ano} anos(s)  {mes} mes(es)  {dias} dias")