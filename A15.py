def max_number(a, b, c):
    if a >= b and a >= c:
        print(f"{a} is the largest number")
    elif b >= c:
        print(f"{b} is the largest number")
    else:
        print(f"{c} is the largest number")

max_number(6, 7, 3)
