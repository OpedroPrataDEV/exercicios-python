num=int(input())
fatorial=num
while(num>=2):
    fatorial*=num-1
    num=num-1
print(f'{fatorial}')