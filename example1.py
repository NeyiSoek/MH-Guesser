legs = 0
wings = 0
habitat = ['dessert', 'Tundra', 'Forest',]
game = ['Monster Hunter', 'Monster Hunter G']
gameSelection = ''
canFly = None
monster = [legs, wings, habitat,game, canFly]

print("This a menu for your favorite Monster Hunter Monster")

print("Your monster can fly?")
answer = input("1=Yes\n2=No\n")
if answer == '1':
    canFly = True
else:
    canFly = False

print(canFly)
