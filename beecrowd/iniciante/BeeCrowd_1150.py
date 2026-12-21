x=int(input())
z=int(input())
soma=x
cont=1

while(z<=x):
    z=int(input())

proximo=x+1

while(soma<z):
    soma+=proximo
    proximo+=1
    cont+=1

print(f'{cont}')


