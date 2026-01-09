def registrar_produtos():
    global total
    total = 0
    preço =float(input("Qual é o preço do produto?"))
    while preço != 0:
        total = total + preço
        preço = float(input("Qual é o preço do produto?"))


def aplicar_pagamento(total):
    while troco < 0:
        print("O seu pagamento está a ser calculado!")
        print("Pagamento:",total,"euros")
        pagamento = float(input("Introduza o montante:"))
        troco= pagamento - a
        print(f"O teu troco é ",troco)
    return troco


print("Bem vindo a caixa de supermercado!")
preço_total= registrar_produtos()
troco_dado= aplicar_pagamento(total)
print(preço_total)
print(troco_dado)
