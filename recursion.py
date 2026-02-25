def factorial(n):
    if n == 0 or n == 1:
        return 1
    
    ans = factorial(n-1)
    return n*ans


print(factorial(5))