def generator(n = 0, max = 10):
    while True:
        yield n

        n = n + 1

        if n > max:
            return

gen = generator()

for g in gen:
    print(g)
        