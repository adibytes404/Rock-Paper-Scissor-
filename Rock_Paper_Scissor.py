rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

print (' Welcome to rock, paper & scissor game')
import random
c = random.randint(0,2)
u =  int(input( " For Rock choose '0' \n For Paper choose '1' \n For Scissor choose '2'"))
if u>2 and u<0:
    print(" INVALID INPUT ")
else:
    game_img = [rock,paper,scissors]
    print ("COMPUTER HAS CHOSEN \n ",game_img[c])
    print ("YOU HAVE CHOSEN \n ",game_img[u])
    if c ==0:
        print(" Computer has chosen 'ROCK' ")
    if c == 1:
        print(" Computer has chosen 'PAPER' ")
    if c == 2:
        print(" Computer has chosen 'SCISSOR' ")
    if c == u:
        print(" Draw ")
    elif u == 0 and c == 2:
        print(" You Win")
    elif u == 2 and c == 0:
        print(" Computer Win")
    elif c > u:
        print(" Computer Win")
    elif c < u:
        print(" You Win")