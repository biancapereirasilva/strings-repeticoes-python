string = input("Digite uma palavra: ")

nova_st = ""

i = 0

while i < len(string): 
    if string[i] == " ":
        pass 
    elif string[i] in "aeiouAEIOU":
        nova_st = nova_st + string[i].upper()
    elif string[i] in "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ":
        nova_st = nova_st + string[i].lower()
    elif string[i] in "0123456789":
        nova_st = nova_st + "*"
    i = i + 1
print(nova_st)
print(nova_st[::-1])