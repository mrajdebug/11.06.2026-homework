import os
os.system ("cls")

class Avto:
    def __init__(self, n: str, r: str, c: int, p: int, t: int):
        self.nomi = n
        self.rangi = r
        self.narxi = c
        self.probeg = p
        self.tezlik = t
    
    def update_probeg(self):
        while True:

            print("\n1 - Probegni ko`paytirish")
            print("2 - Probegni kamaytirish")
            print("0 - Orqaga qaytish")
            s2 = int(input("Qaysi amalni bajarmoqchisiz? >>> (1/2/0) "))

            if s2 == 0:
                print("Orqaga qaytildi...\n")
                return False

            elif s2 == 1:
                ozgartirish = int(input("Probegni qanchaga oshirmoqchisiz? >>> "))
                self.probeg += ozgartirish
                print("Probeg muvaffaqiyatli oshirildi!!!")
                print(f"Yangi probeg: {self.probeg}")
                break

            elif s2 == 2:
                while True:
                    ozgartirish = int(input("Probegni qanchaga kamaytirmoqchisiz? >>> "))
                    if ozgartirish <= self.probeg:
                        self.probeg -= ozgartirish
                        print("Probeg muvaffaqiyatli kamaytirildi!!!")
                        print(f"Yangi probeg: {self.probeg}")
                        break
                    else:
                        print("Probegni asl sonidan oshdi!!!")
                break

            else:
                print("Faqat 1 yoki 2 ni tanlang")
        
    def update_narx(self):
        while True:
            print("\n3 - Narxni ko`paytirish")
            print("4 - Narxni kamaytirish")
            print("5 - Orqaga qaytish")
            s3 = int(input("Qaysi amalni bajarmoqchisiz? >>> (3/4/5) "))

            if s3 == 0:
                print("Orqaga qaytildi...\n")
                return False

            elif s3 == 3:
                narxcha = int(input("Qancha oshirmoqchisiz? >>> "))
                self.narxi += narxcha
                print("Narx muvaffaqiyatli oshirildi")
                print(f"Yangi narx: {self.narxi}")
                break
            elif s3 == 4:
                while True:
                    narxcha = int(input("Qancha kamaytirmoqchisiz? >>> "))
                    if narxcha <= self.narxi:
                        self.narxi -= narxcha
                        print("Narx muvaffaqiyatli kamaytirildi!!!")
                        print(f"Yangi narx: {self.narxi}")
                        break
                    else:
                        print("Kiritilgan narx asl narxdan oshdi!!!")
                break

            else:
                print("Faqat 3 yoki 4 ni tanlang!!!")

c = Avto(
    input("Nomi  >>> "),
    input("Rangi >>> "),
    int(input("Narxi  >>> ")),
    int(input("Probeg >>> ")),
    int(input("Tezlik >>> "))
)
print(f"\nAvto: {c.nomi} | Rang: {c.rangi} | Narx: {c.narxi} | Probeg: {c.probeg} | Tezlik: {c.tezlik}")
print("─" * 45)

while True:
    print("\n1 - Probegni almashtirish")
    print("2 - Narxni almashtirish")
    print("0 - Chiqish")
    s1 = int(input("Qaysi amalni bajarmoqchisiz? >>> (1/2/0) "))
    if s1 == 0:
        print("Dasturdan chiqildi!")
        break
    elif s1 == 1:
        c.update_probeg()
    elif s1 == 2:
        c.update_narx()
    else:
        print("Faqat 1 yoki 2 yoki 3 ni tanlang!!!")
        continue

    while True:
        yana = input("\nYana bir marta amal bajarmoqchimisiz? >>> (ha/yoq) ").lower()
        if yana == "ha":
            break
        elif yana == "yoq":
            print("Dasturdan chiqildi")
            exit()
        else:
            print("Faqat 'ha' yoki 'yoq' tanlang!!!")
    