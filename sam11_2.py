def fib(num):
    a, b = 1, 1
    for i in range(num):
        yield a
        a, b = b, a+b

for item in fib(200):
    print(item)


