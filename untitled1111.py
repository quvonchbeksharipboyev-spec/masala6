 # 1
A = int(input("While1 uchun A: "))
B = int(input("While1 uchun B: "))
count = 0
temp = A
while temp >= B:
    temp -= B
    count += 1
print("While1:", count, temp)

# 2
A = int(input("\nWhile2 uchun A: "))
B = int(input("While2 uchun B: "))
count = 0
while A >= B:
    A -= B
    count += 1
print("While2:", count)

# 3
N = int(input("\nWhile3 uchun N: "))
K = int(input("While3 uchun K: "))
q = 0
while N >= K:
    N -= K
    q += 1
print("While3:", q, N)

# 4
n = int(input("\nWhile4 uchun n: "))
temp = n
while temp % 3 == 0:
    temp //= 3
if temp == 1:
    print("While4: 3 ning darajasi")
else:
    print("While4: 3 ning darajasi emas")

# 5
n = int(input("\nWhile5 uchun n: "))
k = 0
temp = n
while temp % 2 == 0:
    temp //= 2
    k += 1
print("While5:", k if temp == 1 else "2 ning darajasi emas")

# 6
n = int(input("\nWhile6 uchun n: "))
result = 1
i = n
while i > 0:
    result *= i
    i -= 2
print("While6:", result)

# 7
n = int(input("\nWhile7 uchun n: "))
k = 1
while k * k <= n:
    k += 1
print("While7:", k)

# 8
n = int(input("\nWhile8 uchun n: "))
k = 1
while (k + 1) * (k + 1) <= n:
    k += 1
print("While8:", k)

# 9
n = int(input("\nWhile9 uchun n: "))
k = 0
power = 1
while power <= n:
    power *= 3
    k += 1
print("While9:", k)

# 10
n = int(input("\nWhile10 uchun n: "))
k = 0
power = 1
while power * 3 <= n:
    power *= 3
    k += 1
print("While10:", k)

# 11
n = int(input("\nWhile11 uchun n: "))
k = 0
s = 0
while s < n:
    k += 1
    s += k
print("While11:", k, s)

# 12
n = int(input("\nWhile12 uchun n: "))
k = 0
s = 0
while s + (k + 1) <= n:
    k += 1
    s += k
print("While12:", k, s)

# 13
a = float(input("\nWhile13 uchun a: "))
k = 0
s = 0
while s < a:
    k += 1
    s += 1 / k
print("While13:", k, s)

# 14
a = float(input("\nWhile14 uchun a: "))
k = 0
s = 0
while s + 1/(k+1) <= a:
    k += 1
    s += 1 / k
print("While14:", k, s)

# 15
S = float(input("\nWhile15 uchun boshlang'ich summa: "))
p = float(input("Foiz (%): "))
months = 0
target = 2 * S
while S < target:
    S += S * p / 100
    months += 1
print("While15:", months, S)