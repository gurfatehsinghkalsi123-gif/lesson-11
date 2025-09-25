num = int(input("Enter a number: "))

if num < 0:
    num = -num

n = num
count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        n //= 10
        count += 1

print("The number of digits is:", count)
