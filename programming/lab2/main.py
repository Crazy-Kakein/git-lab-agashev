#1
n = int(input("n: "))
B = [float(input(f"B[{i+1}] = ")) for i in range(n)]
C = 0
for i in range(n):
    C += (i + 1) / (B[i] + 1)

print(f"Сумма C = {C}")

#2
n = int(input("Сколько элементов в массиве? "))
y = []

for i in range(n):
    x = float(input(f"Введите элемент {i+1}: "))
    y.append(x)

a = float(input("Начало отрезка: "))
b = float(input("Конец отрезка: "))

summa = 0
count = 0

for x in y:
    if a <= x <= b:
        summa = summa + x
        count = count + 1

print("Количество элементов:", count)
print("Сумма элементов:", summa)
#3
n = int(input("Сколько элементов в массиве? "))
y = []

for i in range(n):
    x = float(input(f"Введите элемент {i+1}: "))
    y.append(x)

min_index = 0
min_abs = abs(y[0])

for i in range(1, n):
    if abs(y[i]) < min_abs:
        min_abs = abs(y[i])
        min_index = i

print(f"Номер элемента: {min_index + 1}")
print(f"Сам элемент: {y[min_index]}")
#4
n = int(input("Количество элементов: "))
x = [float(input(f"Элемент {i+1}: ")) for i in range(n)]

found = False

for i in range(n):
    if x[i] > 0:
        print("Номер положительного элемента:", i + 1)
        found = True
        break

if not found:
    print("Положительных элементов нет.")
