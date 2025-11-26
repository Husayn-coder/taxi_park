class Product:
    def __init__(self, title, price,year):
        self.title = title
        self.price = price
        self.year = year
        self.baza=[]

class Drink(Product):
    def __init__(self, title, price, year,volume,ingredients):
        Product.__init__(self, title, price, year)
        self.ingredients = ingredients
        self.volume = volume
        self.drink_baza=[]

    def add_drink(self):
        title=input("title:")
        price=input("price:")
        year=input("year:")
        volume=input("volume:")
        ingredients=input("ingredients:")
        a=Drink(title,price,year,volume,ingredients)
        self.drink_baza.append(a)

    def view_drink(self):
        if not self.drink_baza:
            print("Drink bo'sh")
            return
        for item in self.drink_baza:
            print(item.title, item.price, item.year, item.volume, item.ingredients)

    def update_drink(self):
        if not self.drink_baza:
            print("Drink bo'sh")
            return
        for i, item in enumerate(self.drink_baza):
            print(f"{i + 1}. {item.title} - {item.price} - {item.year}")
        index = int(input("Qaysi drinkni o'zgartirasiz? ")) - 1
        if index < 0 or index >= len(self.drink_baza):
            print("Noto‘g‘ri tanlov!")
            return
        product = self.drink_baza[index]
        print("1.title\n2.price\n3.year\n4.volume\n5.ingredients")
        choice = int(input("Nimani? "))
        if choice == 1:
            product.title = input("Yangi title: ")
        elif choice == 2:
            product.price = input("Yangi price: ")
        elif choice == 3:
            product.year = input("Yangi year: ")
        elif choice == 4:
            product.volume = input("Yangi volume: ")
        elif choice == 5:
            product.ingredients = input("Yangi ingredients: ")
        else:
            print("Noto‘g‘ri tanlov!")


class Phone(Product):
    def __init__(self, title, price, year,size,px):
        Product.__init__(self, title, price, year)
        self.size = size
        self.px = px
        self.phone_baza=[]

    def add_phone(self):
        title=input("title:")
        price=input("price:")
        year=input("year:")
        size=input("size:")
        px=input("px:")
        a=Phone(title,price,year,size,px)
        self.phone_baza.append(a)

    def view_phone(self):
        if not self.phone_baza:
            print("Phone bo'sh")
        for item in self.phone_baza:
            print(item.title, item.price, item.year, item.size, item.px)

    def update_phone(self):
        if not self.phone_baza:
            print("Phone bo'sh")
        for i, item in self.phone_baza:
            print(f"{i + 1}. {item.title} - {item.price} - {item.year}")
        index = int(input("Qaysi drinkni o'zgartirasiz? ")) - 1
        if index < 0 or index >= len(self.phone_baza):
            print("Noto‘g‘ri tanlov!")
            return
        product = self.phone_baza[index]
        print("1.title\n2.price\n3.year\n4.volume\n5.ingredients")
        choice = int(input("Nimani? "))
        if choice == 1:
            product.title = input("Yangi title: ")
        elif choice == 2:
            product.price = input("Yangi price: ")
        elif choice == 3:
            product.year = input("Yangi year: ")
        elif choice == 4:
            product.size = input("Yangi size: ")
        elif choice == 5:
            product.px = input("Yangi px: ")
        else:
            print("Noto‘g‘ri tanlov!")

class Car(Product):
    def __init__(self, title, price, year,speed,engine):
        Product.__init__(self, title, price, year)
        self.speed=speed
        self.engine=engine
        self.car_baza=[]

    def add_car(self):
        title=input("title:")
        price=input("price:")
        year=input("year:")
        speed=input("speed:")
        engine=input("engine:")
        a=Car(title,price,year,speed,engine)
        self.car_baza.append(a)

    def view_car(self):
        if not self.car_baza:
            print("Car bo'sh")
        for item in self.car_baza:
            print(item.name, item.price, item.year,item.speed, item.engine)

    def update_car(self):
        if not self.car_baza:
            print("Car bo'sh")
        for i, item in enumerate(self.car_baza):
            print(f"{i + 1}. {item.title} - {item.price} - {item.year}")
        index = int(input("Qaysi drinkni o'zgartirasiz? ")) - 1
        if index < 0 or index >= len(self.car_baza):
            print("Noto‘g‘ri tanlov!")
            return
        product = self.car_baza[index]
        print("1.title\n2.price\n3.year\n4.volume\n5.ingredients")
        choice = int(input("Nimani? "))
        if choice == 1:
            product.title = input("Yangi title: ")
        elif choice == 2:
            product.price = input("Yangi price: ")
        elif choice == 3:
            product.year = input("Yangi year: ")
        elif choice == 4:
            product.volume = input("Yangi volume: ")
        elif choice == 5:
            product.ingredients = input("Yangi ingredients: ")
        else:
            print("Noto‘g‘ri tanlov!")

def manager():
    drink = Drink("", "", "", "", "")
    phone = Phone("", "", "", "", "")
    car = Car("", "", "", "", "")

    while True:
        print("\n--- SHOP MANAGER ---")
        print("1. Drink")
        print("2. Phone")
        print("3. Car")
        print("0. Exit")
        choice = input("Tanlang: ")
        if choice == "0":
            print("Dastur tugadi!")
            break
        elif choice == "1":
            while True:
                print("\n--- DRINK MENU ---")
                print("1. Add Drink")
                print("2. View Drink")
                print("3. Update Drink")
                print("0. Back")

                d = input("Tanlang: ")
                if d == "1":
                    drink.add_drink()
                elif d == "2":
                    drink.view_drink()
                elif d == "3":
                    drink.update_drink()
                elif d == "0":
                    break
                else:
                    print("Noto‘g‘ri tanlov!")

        elif choice == "2":
            while True:
                print("\n--- PHONE MENU ---")
                print("1. Add Phone")
                print("2. View Phone")
                print("3. Update Phone")
                print("0. Back")

                p = input("Tanlang: ")

                if p == "1":
                    phone.add_phone()
                elif p == "2":
                    phone.view_phone()
                elif p == "3":
                    phone.update_phone()
                elif p == "0":
                    break
                else:
                    print("Noto‘g‘ri tanlov!")

        elif choice == "3":
            while True:
                print("\n--- CAR MENU ---")
                print("1. Add Car")
                print("2. View Car")
                print("3. Update Car")
                print("0. Back")

                c = input("Tanlang: ")
                if c == "1":
                    car.add_car()
                elif c == "2":
                    car.view_car()
                elif c == "3":
                    car.update_car()
                elif c == "0":
                    break
                else:
                    print("Noto‘g‘ri tanlov!")
        else:
            print("Noto‘g‘ri tanlov!")
manager()
