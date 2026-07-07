import random

score = 0



for i in range(10):
    
    print("Question",i+1)
    
    number1 = random.randint(1, 100)

    number2 = random.randint(1, 100)


    
    print("What is", number1, "+", number2, "?")
    answer = float(input("Your answer: "))

    real = number1 + number2

    if answer == real:
        print("Correct!")
    else:
        print("Incorrect. The answer was", real)
    
    if answer == real:
        
        score = score + 1
    
print("You got", score, "out of 10")

