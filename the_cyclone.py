altura = int(input("Digite a sua altura sem a virgula/ponto?"))
valor = int(input("Digite quantos creditos voce tem?"))

if altura >= 137 and valor >= 10:
    print("Aproveite o passeio!")
elif altura < 137 and valor >= 10:
    print ("Você não é alto o suficiente para andar!")
elif altura >= 137 and valor < 10:
    print("Você não tem créditos suficientes.")
else:
    print("Você não atendeu os requisitos de altura e valor.")