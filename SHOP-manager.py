import json
import re
projects = {
    12344: {
        "title": "S25",
        "price": "$1200",
        "year": "2025",
        "type": "phone"
    },
    12345: {
        "title": "Artel",
        "price": "$13000",
        "year": "2020",
        "type": "TV"
    },
    12346: {
        "title": "HP",
        "price": "$10000",
        "year": "2022",
        "type": "PC"
    }
}

def add_phone(d: dict):
    number = input("ID: ")
    title = input("Title: ")
    price = input("Price: $")
    year = input("Year: ")
    a = {
        int(number): {
            "title": title,
            "price": price,
            "year": year,
            "type": "phone"
        }
    }
    d.update(a)

def view_phone(d: dict):
    for k, v in d.items():
        if v["type"] == "phone":
            print(f"ID:{k}, Title:{v['title']}, Price:{v['price']}, Year:{v['year']}")

def manage_phone(d: dict):
    while True:
        print("\n1. View Phones\n2. Add Phone\n3. Exit")
        code = input("Tanlang: ")
        if code == "1":
            view_phone(d)
        elif code == "2":
            add_phone(d)
        elif code == "3":
            break
        else:
            print("Xato")
# ///////////////
def add_TV(d: dict):
    number = input("ID: ")
    title = input("Title: ")
    price = input("Price: $")
    year = input("Year: ")
    a = {
        int(number): {
            "title": title,
            "price": price,
            "year": year,
            "type": "TV"
        }
    }
    d.update(a)

def view_TV(d: dict):
    for k, v in d.items():
        if v["type"] == "TV":
            print(f"ID:{k}, Title:{v['title']}, Price:{v['price']}, Year:{v['year']}")

def manage_TV(d: dict):
    while True:
        print("\n1. View TV\n2. Add TV\n3. Exit")
        code = input("Tanlang: ")
        if code == "1":
            view_TV(d)
        elif code == "2":
            add_TV(d)
        elif code == "3":
            break
        else:
            print("Xato")
# ///////////////////
def add_PC(d: dict):
    number = input("ID: ")
    title = input("Title: ")
    price = input("Price: $")
    year = input("Year: ")
    a = {
        int(number): {
            "title": title,
            "price": price,
            "year": year,
            "type": "PC"
        }
    }
    d.update(a)

def view_PC(d: dict):
    for k, v in d.items():
        if v["type"] == "PC":
            print(f"ID:{k}, Title:{v['title']}, Price:{v['price']}, Year:{v['year']}")

def manage_PC(d: dict):
    while True:
        print("\n1. View PC\n2. Add PC\n3. Exit")
        code = input("Tanlang: ")
        if code == "1":
            view_PC(d)
        elif code == "2":
            add_PC(d)
        elif code == "3":
            break
        else:
            print("Xato")


print("1. Phone\n2. TV\n3. PC")
base = input("Tanlang: ")

if base == "1":
    manage_phone(projects)
elif base=="2":
    manage_TV(projects)
elif base=="3":
    manage_PC(projects)