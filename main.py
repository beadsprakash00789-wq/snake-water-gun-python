print("welcome in game world")
print('''1 for snake 
0 for water 
and -1 for gun''')
import random
computer=random.choice([1,0,-1])
userinput=int(input("enter your number"))
dict={1:"snake",0:"water",-1:"gun"}
print(f"\nyou choose {dict[userinput]} and computer choose {dict[computer]}")
try:
    if(userinput==computer):
        print("its draw")
    elif (userinput-computer==1) or (userinput- computer==-2):
        print("you won")
    elif (userinput-computer==-1) or (userinput-computer==2):
        print("you lose")
except ValueError:
     print(" you enter invalid value")