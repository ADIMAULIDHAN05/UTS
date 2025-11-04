soal4=""
soal5=""
soal6=""
soal7=""
soal8=""
soal9=""
soal10=""
soal11=""
soal12=""
soal13=""
soal14=""
soal15=""
soal16=""
soal17="" 
soal18=""
soal19="" 
soal20=""
soal21=""
soal22=""
soal23="" 
soal24=""
soal25=""
soal26=""
soal27=""
soal28=""
soal29="" 
soal30="" 



for i in range(1, 7):
    soal4 += str(i) * i
print ("soal nomor 4 :"+ soal4)

for p in range(6, 0, -1):
    soal5 += str(p) * p
print("soal nomor 5 :"+soal5)

for a in range(1, 7):
    for b in range(1, a + 1):
        soal6 += str(b)
print ("soal nomor 6 :"+soal6)

for a in range(6, 0, -1):
    for b in range(a, 0 , -1):
        soal7 += str(b)
print("soal nomor 7 :"+soal7)
 
soal8 +="1" * 2
soal8 +="2"
soal8 +="3" * 3
for i in range (1,5):
    soal8 += str(i)
soal8 +="5" * 5
for i in range (1, 7):
    soal8 += str(i)
print("soal nomor 8 :"+soal8)

soal9 +="1"
soal9 +="2" * 2
soal9 +="123"
soal9 +="4" * 4
for i in range(1, 6):
    soal9 += str(i)
soal9 +="6" * 6
print("soal nomor 9 :"+ soal9)

for i in range(6, 0, -1):
    soal10 += str(i)
soal10 +="5" * 4
for i in range(5, 0, -1):
    soal10 += str(i)
soal10 +="3" * 2
for i in range(3, 0, -1):
    soal10 += str(i)
soal10 +="1"
print("soal nomor 10 :"+soal10)

soal11 +="6" * 6
for i in range(6, 0, -1):
    soal11 += str(i)
soal11 +="4" * 4
for i in range(4, 0, -1):
    soal11 += str(i)
soal11 +="221"
print("soal nomor 11 :"+soal11)

soal12 +="1"
soal12 +="2" * 2
soal12 +="123"
soal12 +="12345"
for i in range(1, 5):
    soal12 +="5"
soal12 +="6" * 6
soal12 +="1234567"
for i in range(1, 9):
    soal12 += str(i)
soal12 +="9" * 9
print("soal nomor 12 :"+ soal12)


soal13 +="1"
for i in range(1, 3):
    soal13 += str(i)
for i in range(3, 4):
    soal13 += str(i) * i
soal13 +="12345"
soal13 +="123456"
soal13 +="7"*7
soal13 +="8"*8
for i in range(1, 10):
    soal13 += str(i)
print("soal nomor 13 :"+ soal13)

soal14 +="8" * 8
soal14 +="7" * 7
for i in range(7, 0, -1):
    soal14 += str(i)
for i in range(5, 0, -1):
    soal14 += str(i)
soal14 +="4" * 4
soal14 +="3" * 3
soal14 +="21"
soal14+= str(i)
print("soal nomor 14 :"+ soal14)

for i in range(8, 0, -1):
    soal15 += str(i)
for i in range(7, 0, -1):
    soal15 += str(i)
soal15 +="6" * 6
soal15 +="5" * 5
for i in range(4, 0, -1):
    soal15 += str(i)
for i in range(3, 0, -1):
    soal15 += str(i)
soal15 +="21"
soal15 += str(i)
print("soal nomor 15 :"+ soal15)

n = 1
terms = 12
for i in range(terms):
    soal16 += str(n) + " "
    if i % 2 == 0:
        n += 4
    else:
        n -= 2
print("soal nomor 16 :"+ soal16)

n = 2
for i in range(10):
    soal17 += str(n) + " "
    if i % 2 ==0:
        n +=10
    else:
        n -=5
print("soal nomor 17 :"+ soal17)

n = 5
for i in range(12):
    soal18 += str(n) + " "
    if i % 2 == 0:
        n -= 3
    else:
        n += 5
print("soal nomor 18 :"+ soal18)

n = 3
for i in range(10):
    soal19 += str(n)+ " "
    if i % 2 == 0:
        n *=3
    else:
        n -=5
print("soal nomor 19 :"+ soal19)

n = 1
increments =[1, 2, 3]
for i in range(13):
    soal20 += str(n)+" "
    step = increments[i % 3]
    n += step
print("soal nomor 20 :"+ soal20 )

n = 1
for i in range(10):
    soal21 += str(n)+" "
    n *=2
print("soal nomor 21 :"+ soal21)

n = 3
faktorial = 1
soal22 = str(n)+ "! = "
for i in range(n, 0, -1):
    soal22 += str(i) + " "
    if i > 1:
        soal22 += " % "
    faktorial *= i
    soal22 += "=" + str(faktorial)
print("soal nomor 22 :"+ soal22)

maks = 45
a, b =0, 1
soal23 += str(a) +" "+ str(b) +" "
while True:
    c = a + b
    if c > maks:
        break
    soal23 += str(c)+","
    a, b = b, c
print("soal nomor 23 :"+soal23)

n_awal = 3
n_ahir = 30
for i in range(n_awal, n_ahir + 1):
    if i % 3 == 0:
        soal24 += str(i) + " "
print("soal nomor 24 :"+soal24)

n_awal = 4
n_ahir = 40
for i in range(n_awal, n_ahir + 1):
    if i % 4 == 0:
        soal25 += str(i) + " "
print("soal nomor 25 :"+soal25)

n_awal = 1
n_ahir = 10
jumlah_bulat_positif = 0
for i in range(n_awal, n_ahir + 1):
    if i > 0:
        jumlah_bulat_positif += 1
        soal26 += str(i) + " "
print("soal nomor 26 :"+ soal26)
print("total bilangan bulat positif dari", n_awal, n_ahir )

awal = 1
n_ahir = 20
total_genap = 0
for i in range(n_awal, n_ahir + 1):
    if i % 2 == 0:
        total_genap += i
        soal27 += str(i) + " "
print("soal nomor 27 :"+ soal27)

awal = 1
n_ahir = 20
total_genap = 0
for i in range(n_awal, n_ahir + 1):
    if i % 2 != 0:
        total_genap += i
        soal28 += str(i) + " "
print("soal nomor 28 :"+ soal28)

n_awal = 1
n_ahir = 20
jumlah_ganjil= 0
for i in range(n_awal, n_ahir + 1):
    if i % 2 !=0:
        jumlah_ganjil+=1
print("soal nomor 28 :")
print(" total bilanga ganjil dari", n_awal,"hingga", n_ahir,"adalah=", jumlah_ganjil)

n_awal = 10
n_ahir = 30
prima_list = []
for n in range(n_awal, n_ahir, +1):
    if n > 1:
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                break
        else:
            prima_list.append(n)
print("soal nomor 29 : bilangan prima adalah =", end = " ")
for p in prima_list:
    print(f"{p}", end = " " )
print()

n_awal = 10
n_ahir = 30
prima_list = []
for n in range(n_awal, n_ahir, +1):
    if n > 1:
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                break
        else:
            prima_list.append(n)
print("soal nomor 30 :")
print(" bilangan prima :", ' '.join(str(p)for p in prima_list))
print("total bilangan prima :", len(prima_list))


