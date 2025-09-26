import random

'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([-1 ,0 ,1])
youstr = input("Enter your choice : ")
youdict = { "s": 1, "w" : -1 ,"g" : 0}
reverseDict = {1 : "Snake",-1 : "Water", 0 : "Gun"}

you = youdict [youstr]

#By mow we have 2 numbers (variables),you and computer

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")


if(computer == you):
    print("its a draw")
else:
# 

#    if(computer == 1 and you == -1):(Computer - you) =  2
#         print("you lose")
#     elif(computer == 1 and you == 0):(Computer - you) =1
#         print("you Win")
#     elif(computer == -1 and you == 1):(Computer - you) =-2
#         print("you Win")
#     elif(computer == -1 and you == 0):(Computer - you) =-1
#         print("you lose")
#     elif(computer == 0 and you == -1):(Computer - you) = 1
#        print("you Win")
#    elif(computer == 0 and you == 1): (Computer - you) =-1
#         print("you lose") 
 
    if((computer - you) == 1 or -2) :
        print("you win!")
    elif((computer - you) == -1 or  2) :
        print("you Lose ")

    else:
        print("Something Went Wrong") 
    