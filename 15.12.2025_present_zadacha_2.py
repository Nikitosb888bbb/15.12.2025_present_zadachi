n = int(input('Введите число n: '))
while n>=10:
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    n=s
print(f'Цифровой корень числа равен: {n}')