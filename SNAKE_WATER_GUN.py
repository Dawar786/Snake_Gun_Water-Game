import random
x = random.randint(1,3)
def game_win(user,computer):
    if user == computer:
        return None
    #snake vs gun
    if user == 's' and computer == 'g':
        return False
    if user == 'g' and computer == 's':
        return True
    #water vs gun
    if user == 'w' and computer == 'g':
            return True
    if user == 'g' and computer == 'w':
            return False
    #water vs snake
    if user == 'w' and computer == 's':
                return False
    if user == 's' and computer == 'w':
                return True
print("computer's turn : snake (s), water (w), gun (g)")


if x == 1:
    computer = 's'
elif x == 2 :
    computer = 'w'
else:
    computer = 'g'

user = input("your turn : choose (s) or (w) or (g) :- ").lower()

result = game_win(user,computer)
print(f"you choose : {user}")
print(f"computer choose : {computer}")

if result is None:
      print("it's a draw!")
elif result is True:
      print("You Won!")

else:
      print ("You lost!")
