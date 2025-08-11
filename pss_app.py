import random

# my first GitHub project

npc = random.randint(0,2)
user = input(' 0 = Paper\n 1 = Scissors\n 2 = Stone / Rock\n\nChose your Hand :')

players = (npc, user)

for player in players:
    if player == 0:
        player = 'Paper'
    elif player == 1:
        player = 'Scissors'
    else:
        player = 'Stone / Rock'

print(npc, user)