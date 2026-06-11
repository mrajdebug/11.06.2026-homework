import os
os.system ("cls")

class User:
    def __init__(self, n: str, u: str):
        self.name = n
        self.username = u
        self.followers = []
        self.following = []

    def follow(self):
        while True:
            ism = input("Kimni Following ga qo`shmoqchisiz? >>> ")
            self.following.append(ism)
            print("Elementlar muvaffaqiyatli qo`shildi!!!")
            print(f"Yangi following: {self.following}")
            break

    def unfollow(self):
        if len(self.following) == 0:
            print("Following bo'sh, o'chiriladigan hech kim yo'q!")
            return False
        
        while True:
            ism = input("Kimni Following dan o`chirmoqchisiz? >>> ")
            if ism in self.following:
                self.following.remove(ism)
                print("Elementlar muvaffaqiyatli o`chirildi!!!")
                print(f"Yangi following: {self.following}")
                break
            else:
                print(f"'{ism}' following da yo'q! Qayta kiriting.")

    def remove_follower(self):
        if len(self.followers) == 0:
            print("Followers bo'sh, o'chiriladigan hech kim yo'q!")
            return False
        
        while True:
            ism = input("\nKimni followers dan o'chirmoqchisiz? >>> ")
            
            print("Agar chiqmoqchi bo`lsangiz '0' ni kiriting")
            print("\n")
            if ism == "0": 
                print("Orqaga qaytildi...")
                return False
            if ism in self.followers:
                self.followers.remove(ism)
                print("Elementlar muvaffaqiyatli o`chirildi!!!")
                print(f"Yangi followers: {self.followers}")
                break
            else:
                print(f"'{ism}' followers da yo'q! Qayta kiriting.")

u = User(
    input("Name >>> "),
    input("Username >>> ")
)

print(f"\nIsm: {u.name} | Username: {u.username}")
print("-" * 45)

n = int(input("Nechta follower bo`sin? >>> "))
for i in range(n):
    ism = input(f"{i+1}-follower ismi >>> ")
    u.followers.append(ism)

while True:
    print("\n1 - followga element qo`shish")
    print("2 - followingdan element o`chirish")
    print("3 - followersdan element o`chirish")
    print("0 - chiqish")
    s1 = int(input("Qaysi amalni bajarmoqchisiz? >>> "))
    if s1 == 0:
        print("Dastur tugadi!!!")
        break
    elif s1 == 1:
        u.follow()
    elif s1 == 2:
        u.unfollow()
    elif s1 == 3:
        u.remove_follower()
    else:
        print("Faqat 0, 1, 2, 3 ni tanlang!")