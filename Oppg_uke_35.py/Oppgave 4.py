import random
print("Velg et hemmelig tall mellom 1 20")

nummer = (random.randint(1, 21))

def gjett (nummer):
    test = int(input("Skriv tall du gjetter: "))

    if test == nummer:
        print ("Riktig tall")
    elif test > nummer:
        print("For høyt")
        gjett(nummer)
    elif test < nummer:
        print ("For lavt")
        gjett (nummer)

gjett(nummer)