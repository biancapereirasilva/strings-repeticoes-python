x = int(input("Digite o valor da cédula: "))
a = int(input("Digite o valor de uma moeda: "))
b = int(input("Digite o valor da outra moeda: "))

i = 0 

while i * a <= x:
    if (x - i * a) % b == 0:
        print("Possível:", i, "moeda(s) de", a, "e", (x - i * a) // b, "moeda(s) de", b)
        break
    i = i + 1 
else:
    print("Não é possível fazer a troca.")