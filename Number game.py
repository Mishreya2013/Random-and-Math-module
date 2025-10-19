import random 
playing = True
number=str(random.randint(10,20))

print("I will generate a number from the range 10 to 20, and you will have to guess the number one digit at a time")
print("The game ends when you get 1 hero!")
while playing:
  guess=input("Guve me your best guess!")
  if number == guess:
   print("Congratulations!! You have won the game!")
   print("The number was", number)
   break

  else:
   print("Your answer wasnt right. Try again...")
  
  
