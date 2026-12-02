#Foydalanuvchi kiritgan butun sonni **ikkilik sanoq tizimi**ga o‘tkazing.
#Kirish:** bitta butun son `N`
#Chiqish:** ikkilik ko‘rinishdagi `string`

N = int(input("n sonini kiriting: "))

if N == 0:
    print("0")
else:
    natija = ""

    while N > 0:
        qoldiq = N % 2
        natija = str(qoldiq) + natija
        N //= 2

    print(natija)