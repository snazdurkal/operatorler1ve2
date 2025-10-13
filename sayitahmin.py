import random
sayi=random.randint(1,100)
print(sayi)

while 3==3:
    tahmin=int(input("sayiyi tahmin edin:"))

    if tahmin>sayi:
        print("sayiyi küçültün")

    elif tahmin<sayi:
        print("sayiyi büyültün")

    else:
        print("tahmininiz doğrdur")
        break
    fksre