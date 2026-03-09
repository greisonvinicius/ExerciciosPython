def get_item(option):
   if option == 1:
      print("1'🍔 Hamburguer")
   elif option == 2:
      print("2'🍟 Batata Frita")
   elif option == 3: 
      print("3'🥤 Refrigerante'")
   elif option == 4:
      print("4'🍦 Sorvete'")
   elif option == 5:
      print("5'🍪 Biscoito'")
def welcome():
    print('🍔 Hamburguer')
    print('🍟 Batata Frita')
    print('🥤 Refrigerante')
    print('🍦 Sorvete')
    print('🍪 Biscoito')

welcome()

option = int(input('O que você gostaria de pedir? '))
print(get_item(option))