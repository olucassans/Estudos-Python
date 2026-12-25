nome_produto = input("Digite o nome do produto:")
preco_custo = float(input("Digite o preço de custo do produto:"))
preco_venda = float(input("Digite o preço de venda do produto:"))

lucro = preco_venda - preco_custo

print(f"O produto {nome_produto} trouxe {lucro:.2f} de lucro para a empresa.")
