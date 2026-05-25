palavra = input("Digite uma palavra: ")

i = 0

while i < len (palavra):
    print (palavra[0:i+1])
    i = i + 1

while i > 0:
    print (palavra[0:i-1])
    i = i - 1
