a = int(input('Введите число а: '))
b = int(input('Введите число b: '))

if a>b:
    print('Ошибка. Число А не может быть больше числа B.')

for i in range (a, b+1):
    if i < 2:
        continue
    else:
        print(i)

