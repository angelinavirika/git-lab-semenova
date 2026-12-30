f = open("text.txt", "w")

print("Введите текст:")
s = input()

f.write(s)
f.close()

f = open("text.txt", "r")
s = f.read()
f.close()

d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

a = list(d.keys())
a.sort()

f = open("result.txt", "w")

for i in a:
    f.write(i + " : " + str(d[i]) + "\n")

f.close()

m = 0
n = len(s)

for i in d:
    if d[i] > m:
        m = d[i]
        c = i

    if d[i] < n:
        n = d[i]
        b = i

if len(s) > 0:
    print("Самый частый символ:", c)
    print("Самый редкий символ:", b)

k = 0

for i in s:
    if i == " " or i == "," or i == "." or i == "!":
        k += 1

if len(s) > 0:
    print("Среднее число служебных символов:", k / len(s))
else:
    print("Текст пустой")

print("Результат записан в result.txt")
