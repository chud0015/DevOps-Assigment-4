import random
print('Hello chat.\nDo you want to roll dice?\nOf course you do.')
while(True):
    dice = int(input('How many dice do you want to roll? '))
    sides = int(input('How many sides on these wonderful dice? '))
    results = []
    for i in range(0, dice):
        results.append(int(random.random()*sides)+1)
    print(f"WOW! you got {results} for a total of {sum(results)}")
    print("Wonderful. Now let's do that again.")