#QUESTION NO 1
numbers = [12, 45, 8, 23, 67]

def list_length(list):
    print("Length =", len(list))

list_length(numbers)

#QUESTION NO 2

numbers = [12, 45, 8, 23, 67, 34, 90, 15, 56, 78]

def print_list(my_list):

    for i in my_list:
        print(i, end=" ")

print_list(numbers)

#QUESTION NO 3
num = int(input("Enter a number: "))

def factorial(n):

    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial =", fact)

factorial(num)




#QUESTION NO 4
amount = float(input("Enter PKR: "))

def pkr_to_usd(pkr):

    rate = 285

    usd = pkr / rate

    print("USD =", usd)

pkr_to_usd(amount)





#QUESTION NO 5
number = int(input("Enter a number: "))

def check_even_odd(num):

    if num % 2 == 0:
        print("Even Number")

    else:
        print("Odd Number")

check_even_odd(number)