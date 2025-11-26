import json
import re
try:
    with open("cards.json", "r") as f:
        data = json.load(f)
except:
    data = {}

def save_data():
    with (open("cards.json", "w") as f):
        json.dump(data, f, indent=4)

def card_data():
    while True:
     card=input("card number:")
     if card in data:
         a = 3
         while a>0:
          password = input("password:")
          if password==data[card]["password"]:
              manager(card)
          else:
              a-=1
              print("Password xato")
         print("3 marta xato kiritingiz*")
         break
     else:
         print("Bunday karta topilmadi?")


def view_card(d: dict, card: str):
    v = d[card]
    print(f"balance: ${v['balance']} number: {v['number']}")

def plus_b(d:dict, card:str):
    add=int(input("Pul kiriting:$"))
    d[card]["balance"] += add
    print("Pul qo'shildi!")
    save_data()

def minus_b(d:dict, card:str):
    add=int(input("Pul kiriting:$"))
    if add>d[card]["balance"]:
        print("Balance yetarli emas")
    else:
         d[card]["balance"] -= add
         print("Pul olib tashlandi!")
    save_data()

def sms_add(d:dict, card:str):
    while True:
     number=input("raqam kiriting:")
     s=r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
     if re.match(s,number):
         d[card]["number"] = number
         print("SMS xizmati yoqildi")
         save_data()
         return False
     else:
         print("raqamni Noto'g'ri kiritingiz")

def sms_min(d:dict, card:str):
    d[card]["number"] = None
    print("SMS xizmati o'chirildi")
    save_data()

def manager(card:str):
    while True:
     print("<<<Menu>>>")
     print("1.Balance ko'rish\n2.Pul qo'shish\n3.Pul yechish\n4.SMS xizmati yoqish\n5.SMS xizmati o'chirish\n6.Chiqish")
     choice=input("Kiriting:")
     if choice=="1":
         view_card(data,card)
     elif choice=="2":
         plus_b(data,card)
     elif choice=="3":
         minus_b(data,card)
     elif choice=="4":
         sms_add(data,card)
     elif choice=="5":
         sms_min(data,card)
     elif choice=="6":
         break
card_data()
