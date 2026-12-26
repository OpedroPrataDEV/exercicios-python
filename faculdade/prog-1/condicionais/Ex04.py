peso=float(input("Digite seu peso (kg): "))
altura=float(input("Digite sua altura (m): "))
imc=peso/(altura**2)
if imc<18.5:
    print("Você está abaixo do peso")
elif 18.5<=imc<25:
    print("Peso Normal")
else:
    print("Você está acima do peso")