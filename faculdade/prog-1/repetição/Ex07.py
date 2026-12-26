segundos=10
while segundos>0:
    if segundos%2==0:
        print(f'Faltam apenas {segundos} segundos - Não perca essa oportunidade!')
    else:
        print(f"A contagem continua: {segundos} segundos restantes.")
    segundos-=1
print('Aproveite a promoção agora!')