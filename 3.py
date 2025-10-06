def delete_odd(x):
    y = [x[i] for i in range(0, len(x), 2)]
    return y

x = list(map(int, input().split()))
print(x)
x = delete_odd(x)

print(x)