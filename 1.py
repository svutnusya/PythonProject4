n = int(input("Кількість елементів в масиві - "))
x = [int(input()) for i in range(n)]
suma = 0
for element in x:
    if element > 0 and element % 2 == 0:
        suma += element

print(x)
print(suma)