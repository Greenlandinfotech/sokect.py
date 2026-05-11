import random

dice = random.randint(1,6)
print('You rolled a ' + str(dice))

if dice == 6:
  print('You got 6!🥳')
else:
  print('Try again')