import random

question = input ("Question:    ")
random_numero = random.randint (1, 9)

if random_numero == 1: 
    print ("Magic 8 Ball: Yes - definitely.")
elif random_numero == 2:
    print("Magic 8 Ball: It is decidedly so.")
elif random_numero == 3:
    print("Magic 8 Ball: Without a doubt.")
elif random_numero == 4:
    print("Magic 8 Ball: Reply hazy, try again.")
elif random_numero == 5:
    print("Magic 8 Ball: Ask again later.")
elif random_numero == 6:
    print("Magic 8 Ball: Better not tell you now.")
elif random_numero == 7:
    print("Magic 8 Ball: My sources say no.")
elif random_numero == 8:
    print("Magic 8 Ball: Outlook not so good.")
elif random_numero == 9:
    print("Magic 8 Ball: Very doubtful.")
else:
    print("Por Favor digite a pergunta.")