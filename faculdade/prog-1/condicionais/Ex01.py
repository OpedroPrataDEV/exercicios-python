maças=int(input("Digite a quantidade de maçãs vendidas: "))
bananas=int(input("Digite a quantidade de bananas vendidas: "))
if maças>bananas:
    print("As maçãs tiveram mais vendas")
elif bananas>maças:
    print("As bananas tiveram mais vendas")
else:
    print("Houve empate no número de vendas")