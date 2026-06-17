#args and kwargs usage

def add(*args):
    return sum(args)

print(add(1,2,3))
print(add(2,3))

def display(**kwargs):
    print(kwargs)
    return

display(a=1, b=9, c=10)