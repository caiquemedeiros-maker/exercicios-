produtos = []
precos = []
#ler os nomes dos produtos
for i in range(4):
        nome = input("digite o nome do produto: ")
        produtos.append (nome)
print ("lista de produtos", produtos)

#ler preço dos produtos

for i in range(4):
    preco = (float (input("digite os preços dos produtos: ")))
    precos.append(preco)

print ("produtos:", produtos)
print ("precos dos produtos", precos)

#preços do primeiro e ultimo produto

print("primeiro produto: ", produtos[0])
print("preço dele:", precos[0])

print("ultimo produto: ", produtos[3])
print("preco dele:", precos[3])

preco = precos[0] + precos[1] + precos[2] + precos[3]


print("valor total de sua compra sera:", preco )

#novo produto

novo_produto = input("por favor digite outro produto no lugar do primeiro ")
produtos[1] = novo_produto

print("lista atualizada", produtos)

#estoque

estoque = []

for i in range(4):
    estoque.append(int(input("digite a quantidade")))

print("lista completa: ", estoque)
print("primeiro produto ", estoque[0])
print("ultimo produto ", estoque[3])
len(estoque)

