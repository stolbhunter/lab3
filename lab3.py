import matplotlib.pyplot as plt
print("Список правил:")
print("1: если температура высокая или загруженность высокая то высокая скорость")
print("2: если температура средняя и нагруженность средняя то средняя скорость")
print("3: если температура низкая и нагруженность низкая то низкая скорость")
z = int(input("Введите загруженность процессора [0-100]%\n")) #46/63
t = int(input("Введите температуру процессора [30-100]C\n")) #63/84
mm = int(input("Метод модификации: 1-минимум/2-произведение\n"))
msup = int(input("Метод суперпозиции: 1-максимум/2-сумма\n"))
msk = int(input("Метод скаляризации: 1-центр тяжести/2-максимум\n"))
def fuzzy_load_low(t):
    if t <= 30:
        return 1
    if t >= 50:
        return 0
    if t>30 and t<50:
        return (50-t)/20
def fuzzy_load_medium(t):
    if t<30 or t>70:
        return 0
    if t>=30 and t<50:
        return (t-30)/20
    if t>=50 and t<=70:
        return (70-t)/20
def fuzzy_load_high(t):
    if t>=70:
        return 1
    if t<50:
        return 0
    if t>=50 and t<70:
        return (t-50)/20

def fuzzy_temp_low(t):
    if t <= 60:
        return 1
    if t >= 75:
        return 0
    if t>60 and t<75:
        return (75-t)/15
def fuzzy_temp_medium(t):
    if t<60 or t>90:
        return 0
    if t>=60 and t<75:
        return (t-60)/15
    if t>=75 and t<=90:
        return (90-t)/15
def fuzzy_temp_high(t):
    if t>=90:
        return 1
    if t<75:
        return 0
    if t>=75 and t<90:
        return (t-75)/15

def fuzzy_speed_low(t):
    if t <= 30:
        return 1
    if t >= 50:
        return 0
    if t>30 and t<50:
        return (50-t)/20
def fuzzy_speed_medium(t):
    if t<30 or t>70:
        return 0
    if t>=30 and t<50:
        return (t-30)/20
    if t>=50 and t<=70:
        return (70-t)/20
def fuzzy_speed_high(t):
    if t>=70:
        return 1
    if t<50:
        return 0
    if t>=50 and t<70:
        return (t-50)/20
grafr1 = []
grafr2 = []
grafr3 = []
graf = []
grafres = []

print("fuzzy_load_low(z), fuzzy_load_medium(z), fuzzy_load_high(z)")
print(fuzzy_load_low(z), fuzzy_load_medium(z), fuzzy_load_high(z))
print("fuzzy_temp_low(t), fuzzy_temp_medium(t), fuzzy_temp_high(t)")
print(fuzzy_temp_low(t), fuzzy_temp_medium(t), fuzzy_temp_high(t))
r1i = max(fuzzy_temp_low(t), fuzzy_load_low(z))
r2i = min(fuzzy_temp_medium(t), fuzzy_load_medium(z))
r3i = min(fuzzy_temp_high(t), fuzzy_load_high(z))
print(r1i)
print(r2i)
print(r3i)
if mm == 1:
    for i in range(100):
        r1 = fuzzy_speed_low(i)
        r2 = fuzzy_speed_medium(i)
        r3 = fuzzy_speed_high(i)
        if r1 >= r1i:
            grafr1.append(r1i)
        else:
            grafr1.append(r1)
        if r2 >= r2i:
            grafr2.append(r2i)
        else:
            grafr2.append(r2)
        if r3 >= r3i:
            grafr3.append(r3i)
        else:
            grafr3.append(r3)
        graf.append(i)
if mm == 2:
    for i in range(100):
        r1 = fuzzy_speed_low(i)
        r2 = fuzzy_speed_medium(i)
        r3 = fuzzy_speed_high(i)
        grafr1.append(r1*r1i)
        grafr2.append(r2*r2i)
        grafr3.append(r3*r3i)
        graf.append(i)
plt.figure(1)
plt.plot(graf, grafr1, color='red')
plt.title("Модификация (правило 1)")
plt.show(block=False)
#plt.pause(0.5)
#plt.close()

plt.figure(2)
plt.plot(graf, grafr2, color='red')
plt.title("Модификация (правило 2)")
plt.show(block=False)
#plt.pause(0.5)
#plt.close()

plt.figure(3)
plt.plot(graf, grafr3, color='red')
plt.title("Модификация (правило 3)")
plt.show(block=False)
#plt.pause(0.5)
#plt.close()
if msup == 1:
    for i in range(100):
        r = max(grafr1[i], grafr2[i], grafr3[i])
        grafres.append(r)
if msup == 2:
    for i in range(100):
        r = grafr1[i] + grafr2[i] + grafr3[i]
        grafres.append(r)
        
plt.figure(4)
plt.plot(graf, grafres, color = 'magenta')
plt.title("Суперпозиция")
plt.show()
if msk == 1:
    s1 = 0
    s2 = 0
    for i in range(100):
        s1 = s1 + i*grafres[i]
        s2 = s2 + grafres[i]
    res = s1/s2

if msk == 2:
    s1 = 0
    s2 = 0
    for i in range(100):
        if grafres[i] >= s1:
            s1 = grafres[i]
            s2 = i
    res = s2
print(f"Установить скорость вентиляторов на {int(res)}%")
