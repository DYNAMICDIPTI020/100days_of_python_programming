#Happy Number
n = int(input())
temp = n

while temp != 1 and temp != 4:
    sum = 0

    while temp > 0:
        rem = temp % 10
        sum = sum + rem * rem
        temp = temp // 10

    temp = sum

if temp == 1:
    print("Happy Number")
else:
    print("Not Happy Number")