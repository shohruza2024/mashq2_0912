#1-misol
result = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(result)

#2-misol
s = "salom"
result = [ch*2 for ch in s]
print(result)

#3-misol
def grade(t):
    return [
        "A" if x >= 90 else
        "B" if x >= 70 else
        "C" if x >= 50 else
        "D"
        for x in t
    ]

print(grade((95, 67, 40, 82)))

#4-misol
def check_names(lst):
    result = []
    for name in lst:
        if len(name) < 3:
            result.append("juda qisqa")
        elif len(name) <= 5:
            result.append("normal")
        else:
            result.append("uzun")
    return result

print(check_names(["Ali", "Doniyor", "Ziyod", "Noz"]))

#5-misol
a = "salom"
b = "dunyo"

f = lambda x, y: (x + y)[::-1]
print(f(a, b))
