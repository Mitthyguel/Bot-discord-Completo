# Aula 1: Gerenciador de Senhas

import random
caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
comprimento = int(input("Digite o comprimento da senha: "))
senha = ""
for i in range(comprimento):
    senha += random.choice(caracteres)
print("Sua Senha:", senha)