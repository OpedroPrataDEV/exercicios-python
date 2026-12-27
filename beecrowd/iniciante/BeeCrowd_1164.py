#BeeCrowd1164
casos=int(input())
for i in range(1,casos+1):
    soma=0
    num=int(input())
    for i in range(1,num):
        if num%i==0:
            soma+=i
    if soma==num:
        print(f'{num} eh perfeito')
    else:
        print(f'{num} nao eh perfeito')
