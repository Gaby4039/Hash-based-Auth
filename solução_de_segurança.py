#Integrantes: Giulia Sitoni e Gabrielly da Silva Pereira

import hashlib
import os

arquivo = "usuarios.txt"

print("Sistema de cadastro e autenticação com senha em hash MD5.")

while True:
    print("\nOpção 1: Cadastrar")
    print("Opção 2: Autenticar")
    print("Opção 3: Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        usuario = input("Usuário (4 letras): ")
        senha = input("Senha (4 letras): ")

        if len(usuario) != 4 or len(senha) != 4:
            print("Usuário e senha devem conter exatamente 4 caracteres.")
        else:
            hash_senha = hashlib.md5(senha.encode()).hexdigest()
            with open(arquivo, "a") as f:
                f.write(f"{usuario},{hash_senha}\n")
            print("Usuário cadastrado com sucesso.")

    elif opcao == "2":
        tentativas = 0
        autenticado = False

        while tentativas < 3 and not autenticado:
            usuario = input("Usuário: ")
            senha = input("Senha: ")
            hash_senha = hashlib.md5(senha.encode()).hexdigest()

            if os.path.exists(arquivo):
                with open(arquivo, "r") as f:
                    for linha in f:
                        usuario_salvo, hash_salvo = linha.strip().split(",")
                        if usuario == usuario_salvo and hash_senha == hash_salvo:
                            autenticado = True
                            break

            if autenticado:
                print(" Usuário autenticado com sucesso!")
            else:
                tentativas += 1
                print(f"Falha na autenticação. Tentativas restantes: {3 - tentativas}")

        if not autenticado:
            print("Número máximo de tentativas atingido. Tente novamente mais tarde.")

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")