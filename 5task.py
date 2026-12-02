#**Vazifa:** Foydalanuvchidan son olinadi. Uning raqamlari ichidan faqat **toq** 
# raqamlarni chiqaring (tartib saqlanadi).
#Kirish:** bitta butun son `N`
#Chiqish:** toq raqamlar ketma-ketligi

N = int(input("soni kiriting: "))

natija = ""

for i in str(N):
    if int(i) % 2 != 0:
        natija += i

print(natija)  