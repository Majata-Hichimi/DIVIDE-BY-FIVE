#user input
userInput = int(input("ENTER YOUR NUMBER : "))

def isDivisibleByFive(n):
    if n%5 != 0:
        return "THIS IS NOT DIVISABLE BY FIVE"
    else:
        return "THIS IS DIVISABLE BY FIVE"
    

print(isDivisibleByFive(userInput))    