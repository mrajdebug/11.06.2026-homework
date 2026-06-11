import os
os.system ("cls")

class Phone:
    def __init__(self, b: str, m: str, n: int, y: int):
        self.brand = b
        self.model = m
        self.narx = n
        self.yil = y

    def update_price(self):
        while True:

            print("\n1 - Telefon narxini oshirish")
            print("2 - Telefon narxini kamaytirish")
            print("0 - Orqaga qaytish")
            
            s1 = int(input("Qaysi amalni bajarasiz? (1/2) "))

            if s1 == 0:
                print("Orqaga qaytarildi....")
                return False
            
            elif s1 == 1:
                oshirish = int(input("Narxni qanchaga oshirmoqchisiz? >>> "))
                self.narx += oshirish
                print("Telefon narxi muvaffaqiyatli oshirildi!!!")
                print(f"Yangi narx: {self.narx}")
                break
            elif s1 == 2:
                    kamaytirish = int(input("Narxni qanchaga kamaytirmoqchisiz? >>> "))
                    if kamaytirish < self.narx:
                        self.narx -= kamaytirish
                        print("Narx muvaffaqiyatli kamaytirildi!!!")
                        print(f"Yangi narx: {self.narx}")
                        break
                    else:
                        print("Telefonning asl narxidan oshib ketdi!!!")
            else:
                print("Faqat 1/2/3 kiriting!!!")


p = Phone(
    input("Brand >>> "),
    input("Model >>> "),
    int(input("Narx >>> ")),
    int(input("Yil >>> "))
)

print(f"\nBrand: {p.brand} | Model: {p.model} | Narx: {p.narx} | Yil: {p.yil}")
print("-" * 45)

while True:
    print("\n1 - Narxni o`zgartirish")
    print("0 - Dasturni yakunlash")

    savol1 = int(input("Qaysi amalni bajarasiz? >>> "))

    if savol1 == 1:
        p.update_price()
    elif savol1 == 0:
        print("Dastur yakunlandi!!!")
        break
    else:
        print("Faqat 1 yoki 2 ni tanlang!!!")
