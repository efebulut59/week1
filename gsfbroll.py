import random
def roll():
    r1 = random.randint(1,6)
    r2 = random.randint(1,6)
    if r1 % 2 == 0 and r2 % 2 == 0:
     print("FB win")
    elif r1 % 2 == 1 and r2 % 2 == 1:
     print("GS win")
    else:
      print("equal")
roll()
