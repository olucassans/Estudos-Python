nome_produto = input("Digite o nome do produto: ")
preco_custo = float(input("Digite o preço de custo do produto: "))
preco_venda = float(input("Digite o preço de venda do produto: "))

lucro = preco_venda - preco_custo


if lucro > 0:
    margem_de_lucro = (lucro / preco_venda) * 100
    print(f"Obtivemos um lucro de: R$ {lucro:.2f}")
    print(f"A margem de lucro foi de: {margem_de_lucro:.2f}%")

elif lucro < 0:
    print(f"Obtivemos prejuizo de: R$ {lucro:.2f}")

else:
    print("Não obtivemos nem lucro e nem prejuizo.")