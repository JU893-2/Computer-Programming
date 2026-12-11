# Um, Jongwon
# Computer Programming Period 4
# Assignment : Homework 7
# 12/1/2026

def make_shirt(size, message):
    print(f"shirt size {size} message {message}")

make_shirt("large", "code is life")
make_shirt(size="medium", message="hello world")

def make_shirt2(size="large", message="i love python"):
    print(f"shirt size {size} message {message}")

make_shirt2()
make_shirt2(size="medium")
make_shirt2("small", "python rules")

def describe_city(city, country="usa"):
    print(f"{city.title()} is in {country.title()}")

describe_city("new york")
describe_city("los angeles")
describe_city("paris", "france")

def city_country(city, country):
    return f"{city.title()}, {country.title()}"

print(city_country("paris", "france"))
print(city_country("tokyo", "japan"))
print(city_country("rome", "italy"))

def make_album(artist, title, songs=None):
    album = {"artist": artist, "title": title}
    if songs != None:
        album["songs"] = songs
    return album

print(make_album("bruno mars", "24k magic"))
print(make_album("michael jackson", "thriller"))
print(make_album("don toliver", "hardstone psycho"))
print(make_album("travis scott", "astroworld", songs=17))

while True:
    artist_input = input("enter artist name or quit: ")
    if artist_input.lower() == "quit":
        break
    title_input = input("enter album title or quit: ")
    if title_input.lower() == "quit":
        break
    print(make_album(artist_input, title_input))

def show_messages(messages):
    for message in messages:
        print(message)

text_messages = ["hello there", "how are you", "see you later"]
show_messages(text_messages)

def send_messages(messages, sent_messages):
    while messages:
        current_message = messages.pop(0)
        print(current_message)
        sent_messages.append(current_message)

messages_list = ["hello there", "how are you", "see you later"]
sent_messages_list = []
send_messages(messages_list, sent_messages_list)
print(messages_list)
print(sent_messages_list)

messages_list2 = ["message 1", "message 2", "message 3"]
sent_messages_list2 = []
send_messages(messages_list2[:], sent_messages_list2)
print(messages_list2)
print(sent_messages_list2)

def make_sandwich(*items):
    print("making sandwich with")
    for item in items:
        print(item)

make_sandwich("ham", "cheese")
make_sandwich("turkey", "bacon", "lettuce", "tomato")
make_sandwich("peanut butter", "jelly")

def make_car(manufacturer, model, **car_info):
    car_info["manufacturer"] = manufacturer
    car_info["model"] = model
    return car_info

car = make_car("subaru", "outback", color="blue", tow_package=True)
print(car)

import shirt_module
shirt_module.make_shirt("large", "import 1")

from shirt_module import make_shirt
make_shirt("medium", "import 2")

from shirt_module import make_shirt as fn
fn("small", "import 3")

import shirt_module as mn
mn.make_shirt("xl", "import 4")

from shirt_module import *
make_shirt("xxl", "import 5")