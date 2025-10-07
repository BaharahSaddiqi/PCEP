def fun(a,b):
    print("Die Summe ist:", a+b)

try:
    assert(print(fun(4,6), None))

except ValueError:
    print("ValueError caught")

except Exception:
    print("Generic exception caught")

except AssertionError:
    print("Some other error")

