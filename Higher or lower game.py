import random
a=random.randint(1,1000)
b=random.randint(1,1000)
should_continue=True
score=0
while should_continue:
    if a == b:
        a = random.randint(1, 1000)
        b = random.randint(1, 1000)
        continue
    print('Your current score is:',score)
    result=input('Which is higher? A or B?').lower()
    if a>b and result=='a':
        score+=1
        a=b
        b=random.randint(1,1000)
    elif a<b and result=='b':
        score += 1
        a = b
        b = random.randint(1, 1000)
    else:
        if a>b:
            print('That is not right,',a,'is greater than',b)
            print('Your final score is',score)
            should_continue=False
        else:
            print('That is not right,',b,'is greater than',a)
            print('Your final score is',score)
            should_continue=False
