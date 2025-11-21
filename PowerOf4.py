def is_power_of_four(n):
    if n <= 0:
        return False
    while n % 4 == 0:
        n //= 4
    return n == 1
number = int(input("Enter a number: "))
if is_power_of_four(number):
    print(f"{number} is a power of 4.")
else:
    print(f"{number} is not a power of 4.")
