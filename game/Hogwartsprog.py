
Grifinória = 0
Corvinal = 0
LufaLufa = 0
Sonserina = 0

escolha1 = int(input("Digite 1 se voce gosta do Amanhecer ou 2 para Anoitecer?  "))
if escolha1 == 1:
   Grifinória = Grifinória + 1
   Corvinal = Corvinal + 1
elif escolha1 == 2:
   LufaLufa = LufaLufa + 1
   Sonserina = Sonserina + 1
else:
    print("Entrada errada!!")
escolha2 = int(input("Quando eu morrer, quero que as pessoas se lembrem de mim como: Digite 1 - O Bom 2 - O Grande 3 - O Sábio 4 - O Ousado  "))
if escolha2 == 1:
   LufaLufa = LufaLufa + 2
elif escolha2 == 2:
   Sonserina = Sonserina +2
elif escolha2 == 3:
   Corvinal = Corvinal + 2
elif escolha2 == 4:
   Grifinória = Grifinória + 2
else:
    print("Entrada errada!")
escolha3 = int(input("Qual tipo de instrumento mais agrada ao seu ouvido?1 - O violino 2 - O trompete 3 - O piano 4 - O tambor  "))
if escolha3 == 1:
   Sonserina = Sonserina + 4
elif escolha3 == 2:
   LufaLufa = LufaLufa + 4
elif escolha3 == 3:
   Corvinal = Corvinal + 4
elif escolha3 == 4:
   Grifinória = Grifinória + 4
else:
    print("Entrada errada!")

print(f"Grifinória : {Grifinória} pontos") 
print(f"LufaLufa : {LufaLufa} pontos" )
print(f"Sonserina : {Sonserina} pontos")
print(f"Corvinal : {Corvinal} pontos")

maior_pontuacao = max(Grifinória, LufaLufa, Sonserina, Corvinal)
if Grifinória == maior_pontuacao:
    print(f"Parabens!! Você esta na casa Grifinória com {Grifinória} pontos")
elif Sonserina == maior_pontuacao:
    print(f"Parabens!! Você esta na casa Sonserina com {Sonserina} pontos")
elif LufaLufa == maior_pontuacao:
   print(f"Parabens!! Você esta na casa LufaLufa com {LufaLufa} pontos")
else:
   print(f"Parabens!! Voê esta na casa Corvinal com {Corvinal} pontos")