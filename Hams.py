class Student:
    def __init__(self, name, phone, age, email):
        self.name = name
        self.phone = phone
        self.age = age
        self.email = email

    def edit(self):
        print("=== Student Edit ===")
        self.name = input(f"name ({self.name}): ")
        self.phone = input(f"phone ({self.phone}): ")
        self.age = input(f"age ({self.age}): ")
        self.email = input(f"email ({self.email}): ")
        print("Updated successfully!\n")


class Group:
    def __init__(self, title, profession):
        self.title = title
        self.profession = profession
        self.students = []

    def add_student(self):
        name = input("name: ")
        phone = input("phone: ")
        age = input("age: ")
        email = input("email: ")
        student = Student(name, phone, age, email)
        self.students.append(student)

    def view_students(self):
        count = 0
        for item in self.students:
            count += 1
            print(f'{count}. name:{item.name}, age:{item.age}')

    def edit(self):
        print("=== Group Edit ===")
        self.title = input(f"title ({self.title}): ") or self.title
        self.profession = input(f"profession ({self.profession}): ")
        print("Updated successfully!\n")


class OTM:
    def __init__(self, title):
        self.title = title
        self.groups = []

    def add_group(self):
        title = input("title:")
        profession = input("profession:")
        group = Group(title, profession)
        self.groups.append(group)

    def view_groups(self):
        count = 0
        for item in self.groups:
            count += 1
            print(f'{count}. title:{item.title} profession:{item.profession}')

    def edit(self):
        print("=== OTM Edit ===")
        self.title = input(f"title ({self.title}): ")
        print("Updated successfully!\n")


class ERP:
    def __init__(self):
        self.title = 'ERP'
        self.otms = []

    def add_otm(self):
        title = input('title:')
        otm = OTM(title)
        self.otms.append(otm)

    def view_otms(self):
        count = 0
        for item in self.otms:
            count += 1
            print(f'{count}. title:{item.title}')


erp = ERP()


def student_manager(group: Group):
    while True:
        kod = input(' 1. add student \n 2. view students \n 3. edit student \n 4. break : ')
        if kod == '1':
            group.add_student()
        elif kod == '2':
            group.view_students()
        elif kod == '3':
            group.view_students()
            idx = int(input("Select student: "))
            group.students[idx - 1].edit()
        else:
            break


def group_manager(group: Group):
    while True:
        kod = input(' 1. add student \n 2. view students \n 3. edit group \n 4. edit student \n 5. break :')
        if kod == '1':
            group.add_student()
        elif kod == '2':
            group.view_students()
        elif kod == '3':
            group.edit()
        elif kod == '4':
            student_manager(group)
        else:
            break


def otm_manager(otm: OTM):
    while True:
        kod = input(' 1. add group \n 2. view groups \n 3. edit otm \n 4. manage group \n 5. break :')
        if kod == '1':
            otm.add_group()
        elif kod == '2':
            otm.view_groups()
        elif kod == '3':
            otm.edit()
        elif kod == '4':
            otm.view_groups()
            idx = int(input("Select group: "))
            group_manager(otm.groups[idx - 1])
        else:
            break


def erp_manager(ep: ERP):
    while True:
        kod = input(' 1. add otm \n 2. view otms \n 3. edit otm \n 4. manage otm \n 5. break :')
        if kod == '1':
            ep.add_otm()
        elif kod == '2':
            ep.view_otms()
        elif kod == '3':
            ep.view_otms()
            idx = int(input("Select OTM: "))
            ep.otms[idx - 1].edit()
        elif kod == '4':
            ep.view_otms()
            idx = int(input("Select OTM: "))
            otm_manager(ep.otms[idx - 1])
        else:
            break

erp_manager(erp)