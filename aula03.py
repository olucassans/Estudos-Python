vendas = []

nome_produto = input("Digite o nome do produto: ")
preco_custo = float(input("Digite o preço de custo do produto: "))
preco_venda = float(input("Digite o preço de venda do produto: "))

lucro = preco_venda - preco_custo

registro = {
    "produto": nome_produto,
    "custo": preco_custo,
    "venda": preco_venda,
    "lucro": lucro
}
vendas.append(registro)
print(vendas)
print(vendas[0]["produto"])