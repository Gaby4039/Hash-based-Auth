#Integrantes: Giulia Sitoni e Gabrielly da Silva Pereira

import hashlib
import os

arquivo = "usuarios.txt"
menu = True

print("Sistema de cadastro e autenticação com senha em hash MD5.")

while menu == True:
    print("Opção 1: Cadastrar")
    print("Opção 2: Autenticar")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        usuario = input("Usuário (4 letras): ")
        senha = input("Senha (4 letras): ")
        tam_usuario = len(usuario)
        tam_senha = len(senha)

        if tam_usuario != 4 or tam_senha != 4:
            print("Usuário e senha devem conter exatamente 4 caracteres.")
        else:
            hash_senha = hashlib.md5(senha.encode()).hexdigest()
            with open(arquivo, "a") as f:
                f.write(f"{usuario},{hash_senha}\n")
            print("Usuário cadastrado com sucesso.")

    elif opcao == "2":
        usuario = input("Usuário: ")
        senha = input("Senha: ")
        hash_senha = hashlib.md5(senha.encode()).hexdigest()
        autenticacao = False

        if os.path.exists(arquivo):
            with open(arquivo, "r") as f:
                for linha in f:
                    usuario_salvo, hash_salvo = linha.strip().split(",")
                    if usuario == usuario_salvo and hash_senha == hash_salvo:
                        autenticacao = True        
                    
            if autenticacao == True:
                print("Usuário autenticado com sucesso!")
            else:
                print("Falha na autenticação")
    else:   
        print("Opção inválida.")
