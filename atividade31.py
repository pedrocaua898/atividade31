# Crie um programa que permita até 3 tentativas de login. 
# Se o usuário errar o nome ou senha três vezes, o acesso deve ser bloqueado
# e o programa exibirá “Usuário bloqueado por excesso de tentativas.”

import os # usei import os para encerrar o programa quanto desse errado.

nome = "Cauã"
senha = 40028922

pedirnome = str(input("Digite seu nome: "))

if pedirnome == nome:
    print("Usuário encontrado.")

else:
    print("Usuário inválido ou não encontrado.")
    os._exit(0)


pedirsenha = int(input("Digite sua senha: "))

if pedirsenha != senha:
    print("Senha incorreta. Tente novamente")

else:
    print("Senha correta!")

pedirsenha = int(input("Digite sua senha: "))

if pedirsenha != senha:
    print("Senha incorreta. Tente novamente")

else:
    print("Senha correta!")

pedirsenha = int(input("Digite sua senha: "))

if pedirsenha != senha:
    print("Usuário bloqueado por limite de tentativas. Tente novamente mais tarde.")

else:
    print("Senha correta!")