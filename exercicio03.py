soma = 0
quantidade = 0
impares_consecutivos = 0

while True: 
    num = int(input("Digite um número inteiro: "))
    
    if num % 2 != 0: 
        impares_consecutivos = impares_consecutivos + 1
    else:                     
        impares_consecutivos = 0

    if impares_consecutivos == 3:
        break
    
    if num > 50:
        soma = soma + num

    if num < 100:
        quantidade = quantidade + 1

print("Soma dos números maiores que 50:", soma)
print("Quantidade de números menores que 100:", quantidade)