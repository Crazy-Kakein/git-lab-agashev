n = int(input("n: "))
B = [float(input(f"B[{i+1}] = ")) for i in range(n)]
C = 0
for i in range(n):
    C += (i + 1) / (B[i] + 1)

print(f"Сумма C = {C}")
