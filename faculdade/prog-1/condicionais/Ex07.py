p1=float(input("Digite a primeira nota: "))
p2=float(input("Digite a segunda nota: "))
p3=float(input("Digite a terceira nota: "))
media=(p1+p2+p3)/3
if media<5:
    print("Reprovado")
elif 5<=media<=7:
    print("Recuperação")
else:
    print("Aprovado")