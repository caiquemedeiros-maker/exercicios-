produtos = []

nome = input("digite o nome do produto:")
preco = float(input("digite o valor dessep produto:"))
quantidade = int(input("digite a quantidade dele:"))


dados = (nome, preco)
estoque = {"quantidade": quantidade}

produtos.append([dados, estoque])


print("======== DADOS DO PRODUTO ==========")
print("nome: ", produtos [0][0][0])
print("preco ", produtos [0][0][1])
print("quantidade: ", produtos[0][1]["quantidade"])