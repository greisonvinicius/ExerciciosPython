rating = float(input("Digite um valor entre 1 - 5 para classificar a sua satisfação: "))
if rating > 4.5:
    print("Extraordinario")
elif rating > 4:
    print("Execelente")
elif rating > 3:
    print("Bom")
elif rating > 2:
    print("Ruim")
elif rating > 1:
    print (" Muito Ruim")
else:
    print("Digite um valor entre 1 - 5")