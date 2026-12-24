casos=int(input())
contador_casos=0
while(contador_casos<casos):
    soma=0
    contador_impar=0
    x,y=map(int,input().split())
    while contador_impar<y:
        if(x%2!=0):
            soma+=x
            contador_impar+=1
        x+=1
    contador_casos+=1
    print(f'{soma}')



        

