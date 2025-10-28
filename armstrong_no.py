def is_armstrong(num):
    temp = num
    digits = 0
    while temp > 0:
        digits += 1
        temp //= 10
    
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10

    if total == num:
        return True
    else:
        return False

n = int(input("Enter a number: "))
if is_armstrong(n):
    print(n, "is an Armstrong number.")
else:
    print(n, "is not an Armstrong number.")
