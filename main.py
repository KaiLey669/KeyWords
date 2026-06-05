def max_number(a, b):
    if a > b:
        return a
    elif b > a:
        return b
    else:
        return a

def empty_function(a, b):
    pass

def even_numbers(n):
    for i in range(n + 1):
        if i % 2 == 0:
            yield i

def test_max_number():
    assert max_number(1, 1) == 1
    assert max_number(0, 1) == 1
    assert max_number(1, 0) == 1
    assert max_number(-1, 0) == 0
    assert max_number(1, -1) == 1

for i in even_numbers(10):
    print(i)

test_max_number()
