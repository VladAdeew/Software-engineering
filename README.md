# Адеев Владислав Николаевич АИС-23-1
# Тема 11. Итераторы и генераторы.
Отчет по Теме #11 выполнил(а):

- Адеев Владислав Николаевич
- АИС-23-1


| Задание  | Лаб_раб | Сам_раб |
| ------------- | ------------- | --- |
| 1 | + | + |
| 2 | + | + |
| 3 | + | - |
| 4 | + | - |
| 5 | + | - |

знак "+" - задание выполнено; знак "-" - задание не выполнено;

## Лабораторная работа №1
### Простой итератор, но у него нет гибкой настройки, например его нельзя развернуть. Он работает просто как next(), но нет prev()
``` Python
numbers = [0, 1, 2, 3, 4, 5]
for item in numbers:
    print(item)
```
### Результат
<img width="1730" height="442" alt="image" src="https://github.com/user-attachments/assets/4aed1d69-d1db-40b3-98f4-723a2a630b4d" />

## Лабораторная работа №2
### Класс итератор с гибкой настройкой и удобными применением
``` Python
class CountDown:
    def __init__(self, start):
        self.count = start+1

    def __iter__(self):
        return self

    def __next__(self):
        self.count -= 1
        if self.count < 0:
            raise StopIteration
        return self.count


if __name__ == '__main__':
    counter = CountDown(5)
    for i in counter:
        print(i)
```
### Результат
<img width="1718" height="438" alt="image" src="https://github.com/user-attachments/assets/048132e0-d963-408a-bf40-a704f141fed2" />

## Лабораторная работа №3
### Генератор списка
``` Python
a = [i**2 for i in range(1, 5)]
print('a - ', a)
for i in a:
    print(i)

print('iter(a) - ', iter(a))
for i in a:
    print(i)
```
### Результат
<img width="1720" height="467" alt="image" src="https://github.com/user-attachments/assets/283ef24e-3aa0-4a52-beca-6c4b33afabcb" />

## Лабораторная работа №4
### Выражения генераторы
``` Python
b = (i**2 for i in range(1, 5))
print(b)
print('first')
for i in b:
    print(i)
print('second')
for i in b:
    print(i)
```
### Результат
<img width="1710" height="472" alt="image" src="https://github.com/user-attachments/assets/ee898347-0396-46ab-a462-d19eed1c2bd2" />

## Лабораторная работа №5
### 5) Такой же счетчик, как и в первом задании, только это генератор и использует yield
``` Python
def countdown(count):
    while count >= 0:
        yield count
        count -= 1

if __name__ == '__main__':
    counter = countdown(5)
    for i in counter:
        print(i)
```
### Результат
<img width="1786" height="470" alt="image" src="https://github.com/user-attachments/assets/9919d10d-fd35-4e2a-84d0-ce0a47b90a2f" />

## Самостоятельная работа №1
### Вас никак не могут оставить числа Фибоначчи, очень уж они вас заинтересовали. Изучив новые возможности Python вы решили реализовать программу, которая считает числа Фибоначчи при помощи итераторов. Расчет начинается с чисел 1 и 1. Создайте функцию fib(n), генерирующую n чисел Фибоначчи с минимальными затратами ресурсов. Для реализации этой функции потребуется обратиться к инструкции yield (Она не сохраняет в оперативной памяти огромную последовательность, а дает возможность “доставать” промежуточные результаты по одному). Результатом решения задачи будет листинг кода и вывод в консоль с числом Фибоначчи от 200.
``` Python
def fib(n):
    a, b = 1, 1
    for item in range(n):
        yield a
        a, b = b, a+b

for item in fib(200):
    print(item)
```
### Результат
<img width="1706" height="461" alt="image" src="https://github.com/user-attachments/assets/716b3186-f555-4599-a945-45d82fe94c49" />

### Вывод
При помощи генератора и инструкции yield, можно ускорить скорость выполнения программы за счёт возможности доставать промежуточные результаты по одному, а не сохранять их в оперативной памяти

## Самостоятельная работа №2
### К коду предыдущей задачи добавьте запоминание каждого числа Фибоначчи в файл “fib.txt”, при этом каждое число должно находиться на отдельной строчке. Результатом выполнения задачи будет листинг кода и скриншот получившегося файла
``` Python
def fib(num):
    a, b = 1, 1
    for item in range(num):
        yield a
        a, b = b, a+b

with open("fib.txt", "w") as f:
    for item in fib(200):
        f.write(str(item))
        f.write("\n")
```
### Результат
<img width="632" height="722" alt="image" src="https://github.com/user-attachments/assets/ed66918d-05dc-4e51-9d37-8423d536d7dd" />

### Вывод
Генераторы очень упрощают и ускоряют работу с большим объемом данных
