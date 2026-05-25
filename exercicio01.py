n = int(input("Digite a quantidade de produtos: "))

maior_reais = 0
maior_percentual = 0

i = 0

while i < n: 
    preco_atual = float(input("Digite o preço atual em R$: "))
    preco_reajustado = float(input("Digite o preço reajustado em R$: "))

    aumento_reais = preco_reajustado - preco_atual 
    aumento_percentual = ((preco_reajustado - preco_atual) / preco_atual) * 100

    if aumento_reais > maior_reais:
        maior_reais = aumento_reais
    
    if aumento_percentual > maior_percentual:
        maior_percentual = aumento_percentual

    i = i + 1 

print("Maior aumento em R$:", maior_reais)
print("Maior aumento em %:", maior_percentual)
