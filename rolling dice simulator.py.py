import random
print("welcome to rolling dice simulator")
choice=input("want to roll the dice?(y/n)")
while(choice=='y'):
    num=random.randint(1,6)
    if num==1:
        print("--------")
        print("        ")
        print("   0    ")
        print("        ")
        print("--------")
    elif num==2:
        print("--------")
        print("        ")
        print("   00   ")
        print("        ")
        print("--------")
    elif num==3:
        print("--------")
        print("        ")
        print("   000  ")
        print("        ")
        print("--------")
    elif num==4:
        print("--------")
        print("        ")
        print("  000   ")
        print("   0    ")
        print("--------")
    elif num==5:
        print("--------")
        print("        ")
        print("   000  ")
        print("    00  ")
        print("--------")
    else:
        print("--------")
        print("        ")
        print("  000   ")
        print("  000   ")
        print("--------")

    choice=input("want to roll the dice?(y/n)")

    if choice=='n':
        print("exit")
