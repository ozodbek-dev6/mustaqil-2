#Berilgan `n` bo‘yicha `1`, `11`, `111`, ... kabi ketma-ketlikdan yig‘indini toping.
#Kirish:** bitta butun son `n`
#Chiqish:** yig‘indi qiymati

n = int(input("n sonini kiriting: "))

yigindi = 0

for i in range(1, n + 1):
    cnt = 0

    for j in range(1, i + 1):
        cnt = cnt * 10 + 1

    print(cnt)
    yigindi += cnt

print(yigindi)