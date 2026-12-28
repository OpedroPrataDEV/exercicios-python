casos=int(input())
for i in range (casos):
    cont=0
    num=int(input())
    for j in range(2,num):
        if(num%j==0):
            cont+=1
    if cont>0:
        print(f'{num} nao eh primo')
    else:
        print(f'{num} eh primo')

