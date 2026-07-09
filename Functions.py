def RemainingPeriod(a , b):
    c = int(0.75 * b)
    d = b - a
    e = d - c
    if e <= 0:
        print("You Can't cut any classes !!")
    else:
        print(f"You can cut {e} classes")

def GPALoT(a, b, c, d, e):
    f = ((a + b) / 150) * 19
    g = (c / 50) * 6
    h = (d / 100) * 25
    e /= 2
    return (f+g+h+e) / 100


def GPAL(a, b, c):
    d = ((a+b) / 100) * 60
    c = (c/50) * 40
    return (d+c) / 100

def GPAT(a, b, c):
    a = (a / 75) * 24
    b = (b / 50) * 16
    c = (c / 100) * 60
    return (a+b+c) / 100

