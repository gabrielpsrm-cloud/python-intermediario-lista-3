servidor = ("192.168.0.1", 8080, "Brasil")
print("Dados do servidor:", servidor)

# servidor[1] = 9090
# Isso gera TypeError: tuplas são imutáveis. Depois de criada,
# nenhum item pode ser alterado, nem apenas a porta.

# Para mudar a porta, criamos uma nova tupla:
servidor_atualizado = (servidor[0], 9090, servidor[2])
print("Servidor atualizado:", servidor_atualizado)
