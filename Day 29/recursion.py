'''
Recursion
A function calls itself to solve a smaller version of the same problem.

'''

# example
def countdown(n):
    if n == 0:      # At "n == 0" recursion stop
        return

    print(n)
    countdown(n - 1)
countdown(5)

'''
importent part of 
1. Base case : condition that stop recursion.

exp:
" if n == 0:
return"

2. Recursive case : The Fuction Called itself with a smaller input. 

exp
countdown(n - 1)

base case -> stop
Recursive Case -> countinue

'''

Factorial Using Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)
print(factorial(5))  # Output: 120

# Recursive Tree

def fun(n):
    if n == 0:
        return 

    print(n)
    fun(n - 1)
    print(n)
fun(3)


    