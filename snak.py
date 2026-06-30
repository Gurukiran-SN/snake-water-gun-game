import random
def check(comp,user):
    if comp==user:
        return 0
    if comp==0 and user==1:
        return -1
    if comp==1 and user==2:
        return -1
    if comp==2 and user==0:
        return -1
    return 1
print("Game details:\n 1:snake drinks water \n 2:snake will die from gun \n 3:water defeats gun \n ")
comp =random.randint(0,2)
user=int(input("Enter 0 for snake,1 for water and 2 for gun:"))
print("you:",user)
print("comp:",comp)

result=check(comp,user)
if result==0:
    print("game is tie")
elif result==-1:
    print("you lose")
else:
    print("you win")