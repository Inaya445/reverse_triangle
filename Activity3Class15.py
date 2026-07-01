rows = int(input("Enter amount of rows : "))
number = 1
for i in range (1, rows + 1) : 
    for j in range (1, rows + 1) : 
        if j<= rows - i : 
            print(" ", end="")
        else : 
            print(number, end="")
            number = number + 1
    print()