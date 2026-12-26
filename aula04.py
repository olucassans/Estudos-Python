vendas = []

while True: 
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
    continuar = input("Desseja cadastrar um novo produto? (s-sim / n-não) ")
    if continuar == "n":
        break #

lucro_total = 0 
quantidade_vendas = 0

for venda in vendas:
    print(venda["produto"])
    lucro_total = lucro_total + venda["lucro"]
    quantidade_vendas = len(venda)

print(f"O Lucro total contabilizado é de: R${lucro_total}")
print(quantidade_vendas)



