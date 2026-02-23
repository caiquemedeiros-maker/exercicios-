print("ola boa noite, poderia me informar as seguintes informacoes: ")

numero = input("numero da conta: ")
nome = input ("seu nome completo ")
saldo = float(input("digite seu saldo: "))

conta = (numero, nome,saldo)

print("=======  DADOS DA CONTA  =======")

print("numero da conta: ", conta[0])
print("nome do cliente: ", conta[1])
print("saldo: ", conta[2])



empresa = ("caique TI", "12.345.567/0001.90", "BELO HORIZONTE")

print("todas as informacoes", empresa)
print("nome da empresa", empresa [0])
print("minha cidade", empresa[2])

