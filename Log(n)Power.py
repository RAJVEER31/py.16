def power(x, y):
    if y == 0:
        return 1
    result = 1
    for _ in range(y):
        result *= x
    return result

x = int(input("enter first number: "))
y = int(input("enter second number: "))
print("the answer is: ", power(x,y))