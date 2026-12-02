#**Vazifa:** N soni berilgan. Dastur uning **musbat yoki manfiy** ekanligini
# va **necha xonali** ekanligini aniqlaydi.
#Kirish:** bitta butun son `N`
#Chiqish:** `"<belgi> va <xona> xonalik"

n = int(input("son: "))

if n < 0:
    belgi = "Manfiy"
    n = n * (-1)
else:
    belgi = "Musbat"

xona = 0

while n > 0:
    n //= 10
    xona += 1

if xona == 0:
    xona = 1

print(belgi, "va", xona, "xonalik")
