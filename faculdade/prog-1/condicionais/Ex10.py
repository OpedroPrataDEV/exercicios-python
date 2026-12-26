renda=int(input("Digite o valor da sua renda mensal: "))
parcela=int(input("Digite o valor da parcela desejada: "))
if renda<=2000:
    print("Empréstimo negado: Renda abaixo ou igual a R$2000")
elif parcela>renda*0.3:
    print('Empréstimo negado: parcela acima de 30% da renda.')
else:
    print("Empréstimo autorizado")
