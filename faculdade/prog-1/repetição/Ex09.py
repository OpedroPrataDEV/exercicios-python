usuario=input("Digite seu nome de usuário: ")
senha=input("Digite sua senha: ")
while len(usuario)<5 or len(senha)<8:
    if len(usuario)<5:
        print("O nome de usuário deve ter no mínimo 5 caracteres")
        usuario=input("Digite seu nome de usuário: ")
        senha=input("Digite sua senha: ")
    elif len(senha)<8:
        print("A senha deve ter no mínimo 8 caracteres")
        usuario=input("Digite seu nome de usuário: ")
        senha=input("Digite sua senha: ")
print("Cadastro Realizado com Sucesso!")
