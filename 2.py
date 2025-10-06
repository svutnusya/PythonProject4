n = 7
a = [
    [1 if j % 2 == 0 else 0 for j in range(n)]
    for i in range(n)
     ]

for row in a:
    for element in row:
        print(element, end='  ')
    print()