class Admin:
    def __init__(self, name, age, phone, password):
        self.name = name
        self.age = age
        self.phone = phone
        self.password = password
        self.admins = []
    def view_admin(self):
        count = 0
        for admin in self.admins:
            count += 1
            print(f'{count}. name:{admin.name}')

    def add_admin(self):
        name=input("name:")
        age=input("age:")
        phone=input("phone:")
        password=input("password:")
        a=Admin(name, age, phone, password)
        self.admins.append(a)

    def remove_admin(self):

        pass

    def auth(self):
        pass


class Workers:
    def __init__(self, name, age, phone):
        self.name = name
        self.age = age
        self.phone = phone
        self.busy_workers = []
        self.free_workers = []
        self.bookings = []
    def view_busy_workers(self):
        count=0
        for worker in self.busy_workers:
            count=count+1
            print(f'{count}. name:{worker.name} age:{worker.age} phone:{worker.phone}')
    def view_free_workers(self):
        count = 0
        for worker in self.free_workers:
            count = count + 1
            print(f'{count}. name:{worker.name} age:{worker.age} phone:{worker.phone}')
        pass

    def add_worker(self):
        name=input("name:")
        age=input("age:")
        phone=input("phone:")
        a=Workers(name, age, phone)
        self.free_workers.append(a)

    def remove_worker(self, cars_obj):
        print("1. Remove busy worker\n2. Remove free worker")
        b = input("code: ")

        if b == "1":
            self.view_busy_workers()
            if not self.busy_workers:
               print("bo'sh")
            else:
                index = int(input("Which one: "))
                worker = self.busy_workers.pop(index - 1)
                self.free_workers.append(worker)

            booking_to_remove = None
            for booking in self.bookings:
                w, c = booking
                if w == worker:
                    cars_obj.busy_cars.remove(c)
                    cars_obj.free_cars.append(c)
                    booking_to_remove = booking
                    break
            if booking_to_remove:
                self.bookings.remove(booking_to_remove)

        elif b == "2":
            if not self.free_workers:
                print("bo'sh")
            else:
                self.view_free_workers()
                index = int(input("Which one: "))
                worker = self.free_workers.pop(index - 1)

    def add_busy_worker(self,cars_obj):
        if len(cars_obj.free_cars)==0:
            print("Cars yoki Workers bo'sh")
        else:
            self.view_free_workers()
            code = int(input("code:"))
            cars_obj.view_free_cars()
            index=int(input("Which one:"))
            car=cars_obj.free_cars[index-1]
            worker = self.free_workers[code - 1]
            self.busy_workers.append(worker)
            self.free_workers.remove(worker)

            cars_obj.free_cars.remove(car)
            cars_obj.busy_cars.append(car)
            self.bookings.append((worker, car))


class Cars:
    def __init__(self, model, year, price):
        self.model = model
        self.year = year
        self.price = price
        self.busy_cars = []
        self.free_cars = []

    def add_cars(self):
        model=input("model:")
        year=input("year:")
        price=input("price:")
        a=Cars(model, year, price)
        self.free_cars.append(a)

    def remove_cars(self):
        self.view_busy_cars()
        index=int(input("Which one:"))
        car=self.busy_cars[index - 1]
        self.busy_cars.remove(car)
        self.free_cars.append(car)

    def view_free_cars(self):
        count = 0
        for car in self.free_cars:
            count = count + 1
            print(f'{count}. model:{car.model} year:{car.year} price:{car.price}')

    def view_busy_cars(self):
        count=0
        for car in self.busy_cars:
            count = count + 1
            print(f'{count}. model:{car.model} year:{car.year} price:{car.price}')
admin=Admin("Ali",45,'908907979',1234)
worker = Workers("Worker 1",45,'908907979')
car=Cars("Model 1",45,'908907979')
def workers():
    while True:
        print("1.View_free workers\n2.View_busy workers\n3.Add_worker\n4.Remove_worker\n5.Add_busy worker\n6.exit")
        code = input("code:")
        if code == "1":
            worker.view_free_workers()
        elif code == "2":
            worker.view_busy_workers()
        elif code == "3":
            worker.add_worker()
        elif code == "4":
            worker.remove_worker(cars)
        elif code == "5":
            worker.add_busy_worker(car)
        else:
            break

def cars():
    while True:
        print("1.View_free cars\n2.View_busy cars\n3.Add_cars\n4.Remove_cars\n5.exit")
        code = input("code:")
        if code == "1":
            car.view_free_cars()
        elif code == "2":
            car.view_busy_cars()
        elif code == "3":
            car.add_cars()
        elif code == "4":
            car.remove_cars()
        else:
            break

def manager_taxi_park(admin: Admin, worker: Workers, car: Cars):
    while True:
        print("<<Menu>>")
        print("1.Workers\n2.Cars\n3.Exit")
        code = input("code:")
        if code == "1":
            workers()
        elif code == "2":
            cars()
        else:
            break

manager_taxi_park(admin, worker, car)
