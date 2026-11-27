#Integrantes: Giulia Sitoni e Gabrielly da Silva Pereira

import hashlib
import time
import string

usuario_alvo = input("Deseja descobrir a senha de qual usuário? ")

# Caracteres permitidos (letras maiúsculas e minúsculas, números e caracteres espaciais selecionados)
caracteres = string.ascii_letters + string.digits + string.punctuation

with open("usuarios.txt", "r") as f:
    for linha in f:
        usuario, hash_senha = linha.strip().split(",")

        if usuario == usuario_alvo: 
            inicio = time.time()
            print("Encontrando senha...")
            for c1 in caracteres:
                for c2 in caracteres:
                    for c3 in caracteres:
                        for c4 in caracteres:
                            tentativa = c1 + c2 + c3 + c4
                            hash_tentativa = hashlib.md5(tentativa.encode()).hexdigest()
                            if hash_tentativa == hash_senha:
                                fim = time.time()
                                print("[+] Senha encontrada:", tentativa, (fim - inicio))
                                exit()

print("[-] Senha não encontrada.")









