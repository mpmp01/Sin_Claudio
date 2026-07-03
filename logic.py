def check_number(n):         #a function: a reausable block of code 
    if n%2 == 0:             # % gives a reminder: Remainder 0 means even
        print(n, "is even")

    else:
        print(n, "is odd ")

for numbers in range (1, 6):   # loop over 1,2,3,4,5

    check_number(numbers)