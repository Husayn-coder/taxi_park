import csv

def add_student():
    name=input("name:")
    phone=input("phone:")
    age=input("age:")
    a=["name","phone","age"]
    with open("student.csv","a",newline="", encoding="utf-8") as f:
        writer=csv.writer(f)
        writer.writerow([name,phone,age])
# add_student()

def read_student():
    with open("student.csv","r",newline="",encoding="utf-8") as f:
        reader=csv.reader(f)
        count=0
        for i in reader:
            if count!=0:
                print(f'{count}. {i[0]} {i[1]} {i[2]}')
            else:
                print(f' {i[0]} {i[1]} {i[2]}')
            count+=1
# read_student()

def manager_student():
    print("1. student kiritish\n2. o'qish")
    code=input("enter code:")
    if code=="1":
        add_student()
    elif code=="2":
        read_student()
manager_student()


contact_manager

import csv

def add_contact():
    name=str(input("name:"))
    number=int(input("number:"))
    order=int(input("order:"))
    with open('contact.csv','a',newline='',encoding='utf-8') as f:
        a=csv.writer(f)
        a.writerow([name,number,order])

def read_contact():
    with open('contact.csv','r',newline='',encoding='utf-8') as f:
        r=csv.reader(f)
        count = 0
        for i in r:
            if count!=0:
                print(f'{count}. {i[0]} {i[1]} {i[2]}')
            else:
                print(f' {i[0]} {i[1]} {i[2]}')
            count+=1

def manage_contact():
    while True:
     print("1.Contact ko'rish\n2.Contact qo'shish\n3.Contact olib tashlash\n4.break")
     choice=(input("Kiriting:"))
     if choice=="1":
         read_contact()
     elif choice=="2":
         add_contact()
     elif choice=="3":
         pass
         # remote_contact()
     elif choice=="4":
         break
manage_contact()













