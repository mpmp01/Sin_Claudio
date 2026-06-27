#crear la funcion 
def check_number(n):
    if (n%2 == 0 ):
        print(n, "is even")
    else:
     print(n, "is odd ")

check_number(5)
check_number(6)
check_number(200)
check_number(5001)

for number in range (1, 11):    
   check_number(number)