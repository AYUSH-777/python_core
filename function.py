def calculateSum(a,b):
    sum = a + b
    print(sum)

def average(a, b):
    print("Average is : ",(a+b)/2)


def returnMultiplication(a, b):
    return a*b

def sum(*numbers):
    sum = 0
    for num in numbers:
        sum = sum + num
    
    print("Total sum is : ",sum)
    print("Avergae is : ", sum/len(numbers))

# calculateSum(4,5)

# calculateSum(34838228,36382282)

# print(returnMultiplication(5,6))

average(6,7)

sum(5,6,7,8,9)