
import random

print("Welcome to Rock-Paper-Scissors!\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins")
print("Rock vs Scissors -> Rock wins")
print("Paper vs Scissors -> Scissors wins\n")

print("Choose an option: \n1.Rock \n2.paper \n3.Scissors \n4.Quit")

ch = int(input("Enter your choice : "))
print("user choice == ", ch)

comp_ch = random.randint(1, 3)
print("comp choice == ", comp_ch)
