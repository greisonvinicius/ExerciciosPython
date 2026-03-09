import random

vida = 100
boss = 70



print("Você é um guerreiro e sua jornada começa aqui e agora")
print("Prepare-se para a batalha!")
print("Voce tem 100 de vida e poucos passos para matar o BOSS e salvar a pricessa!")
print("Aqui esta tudo que precisa saber:")
print(f"Sua vida: {vida} | vida do Boss: {boss}")
print("Good Luck! My friend!")

while vida > 0 and boss > 0:
  escolha = int(input("Escolha umas das ações: 1 - ATACARRR! 2 - CORRER 3 - DEFENDER "))
  
  if escolha == 1:
    print ("Voce o antigiu, mas parece que não fez efeito!")
    damage = random.randint(10, 30)
    boss -= damage
    print(f"Você causou {damage} de dano! Vida do boss: {boss}")
  
  elif escolha == 2:
    print("Nunca se deve correr de uma BATALHAAA!")
    damage = random.randint(50, 100)
    vida -= damage
    if vida <= 0:
      print(" Voce tentou correr, mas o boss te acertou, esta tudo acabado para voce!")
      print(" Você Perdeu!")
    else:
      print("Você conseguiu escapar, mas por sua corvadia a princesa MORRERAA!")
      break
  elif escolha == 3:
    print("Você é maluco de tentar defender esse golpe!")
    damage = random.randint(30, 50)
    vida -= damage
    if vida > 0:
        print("Nossa consegui sobreviver, so por um milagre!")
    else:
        print("Nossa, defendi demais e acabei morrendo!")
        break
  else:
     print("Opção invalida!")

print("\n" + "="*40)
if vida > 0 and boss <= 0:
   print ("Vitoria! você conseguiu vencer e salvar a princesa!")
elif vida <= 0 and boss > 0:
   print("Voce não conseguiu sobreviver a bastalha! Você e a princesa foram devorados!")
else:
   print("Você fugiu da batalha! Você conseguiu escapar, mas por sua corvadia a princesa MORRERAA!")