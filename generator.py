import random

while True:
    range = int(input('Enter a range for the number to be generated: '))
    x = int(input('Enter a number 1-{}: '.format(range)))

    if x > range or x < 1:
        print("Incorrect Input!")
        continue

    while True:
        number = random.randint(1,range)
        if number == x:
            print("you got it right")
            
            break
        else:
            print("the number was",number,"not",x)
            break
    continue
    
