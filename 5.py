def sort_2_lists(x, y):
    n = len(x)
    for i in range(n - 1):
        imax = i
        for j in range(i, n):
            if x[j] > x[imax]:
                imax = j
        x[imax], x[i] = x[i], x[imax]
        y[imax], y[i] = y[i], y[imax]


def digit_counts(x):
    digits = [i for i in range(10)]
    counts = [0 for i in range(10)]

    for digit in x:
        counts[digit] += 1

    for i in range(10):
        print(f"({digits[i]}, {counts[i]})", end=" ")
    print()

    sort_2_lists(counts, digits)

    for i in range(10):
        print(f"({digits[i]}, {counts[i]})", end=" ")
    print()


import random

n = 15 
x = [random.randint(0, 9) for i in range(n)]
print(x)

digit_counts(x)
