#functions and modules in python
#factorial
def factorial(n):
    if n==1 or n==0:
        return 1
    else:
        return n*factorial(n-1)
def print_fact(n):
    res=factorial(n)
    print(res)  
print(factorial(5))     
