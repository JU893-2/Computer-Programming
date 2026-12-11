"""
holiday_tools.py
A ridiculous winter-holiday module for practicing imports in Python.

Put this file in the SAME folder as your own program, then try:
    import holiday_tools
    from holiday_tools import elf_excuse
    from holiday_tools import elf_excuse as excuse
    import holiday_tools as ht

Want to see everything inside? Try:
    print(dir(holiday_tools))
    help(holiday_tools.ugly_sweater)
"""

import random

# ----- Constants (variables meant to stay the same) -----
SEASON_NAME = "Winter Break"
MAX_COCOA = 10        # scientists agree this is the maximum safe amount of cocoa
NICE_LIMIT = 50       # naughty/nice scores above this are "nice"

GIFTS = [
    "one (1) left sock",
    "a slightly used potato",
    "a gift card with $0.03 on it",
    "a rock named Gerald",
    "a sweater three sizes too big",
    "a box of other, smaller boxes",
    "a coupon for one free hug",
    "a robot kit (batteries not included, or possible)",
]

TREATS = ["cookie", "candy cane", "hot cocoa", "gingerbread", "latke",
          "pie", "fruitcake (why?)", "a suspicious green cookie"]

ELF_EXCUSES = [
    "The reindeer ate my homework.",
    "I was stuck in a chimney for three hours.",
    "My hat fell in the hot cocoa again.",
    "A penguin challenged me to a dance-off and I could NOT say no.",
    "I wrapped myself by accident.",
    "The North Pole Wi-Fi was down.",
    "I thought today was Tuesday. It was not Tuesday.",
]

COOKIE_SUSPECTS = ["the dog", "the cat", "Grandma", "your little brother",
                   "a raccoon in a tiny hat", "Santa (on a diet, allegedly)",
                   "nobody... the cookies simply vanished"]

SWEATER_COLORS = ["neon green", "blinding red", "mustard yellow", "glitter purple"]
SWEATER_PATTERNS = ["dancing snowmen", "angry penguins", "reindeer in sunglasses",
                    "flying tacos", "a giant cat face"]
SWEATER_EXTRAS = ["blinking lights", "a built-in pocket for cookies",
                  "jingle bells that never stop jingling", "a tiny cape",
                  "real fur (from where?!)"]


# ----- Greetings -----
def greet(name):
    """Return a festive welcome message."""
    return f"Happy {SEASON_NAME}, {name}!"


def holiday_shout(message):
    """Return the message in ALL CAPS with extra holiday spirit."""
    return message.upper() + "!!! 🎄"


# ----- Random silliness -----
def pick_gift():
    """Return a random (and questionable) gift."""
    return random.choice(GIFTS)


def pick_treats(count):
    """Return a list of `count` random treats."""
    treats = []
    for i in range(count):
        treats.append(random.choice(TREATS))
    return treats


def elf_excuse():
    """Return a random excuse an elf gave for being late to work."""
    return random.choice(ELF_EXCUSES)


def who_ate_the_cookies():
    """Solve the great cookie mystery. (Results may vary.)"""
    return f"The cookies were eaten by {random.choice(COOKIE_SUSPECTS)}."


def reindeer_name(name):
    """Return the reindeer version of a person's name."""
    endings = ["-dasher", "-blitzen", "-prancer", "-sparkle-hooves", "-the-Fluffy"]
    return name + random.choice(endings)


def ugly_sweater():
    """Design a truly terrible holiday sweater."""
    color = random.choice(SWEATER_COLORS)
    pattern = random.choice(SWEATER_PATTERNS)
    extra = random.choice(SWEATER_EXTRAS)
    return f"A {color} sweater covered in {pattern}, with {extra}."


def snowfall(inches=12):
    """Return a random snowfall amount from 0 up to `inches`."""
    return random.randint(0, inches)


def snowball_fight(player, opponent):
    """Simulate an epic snowball fight and return what happened."""
    roll = random.randint(1, 4)
    if roll == 1:
        return f"{player} wins! {opponent} is now a snowman."
    elif roll == 2:
        return f"{opponent} wins! {player} has snow in places snow should never be."
    elif roll == 3:
        return f"It's a tie. Both {player} and {opponent} went inside for cocoa."
    else:
        return f"A dog ran off with all the snowballs. Nobody wins."


# ----- Math-ish holiday functions -----
def days_until(today, holiday_day):
    """Return how many days from `today` until `holiday_day` (same month).
    Returns 0 if the day has already arrived."""
    return max(holiday_day - today, 0)


def add_cocoa(cups, amount):
    """Add cocoa, but never go above MAX_COCOA."""
    return min(cups + amount, MAX_COCOA)


def drink_cocoa(cups, amount):
    """Drink cocoa, but never go below 0."""
    return max(cups - amount, 0)


def naughty_or_nice(name):
    """Use VERY scientific math to decide if someone is naughty or nice."""
    score = (len(name) * 37) % 100
    if score > NICE_LIMIT:
        return f"{name} scored {score}. NICE! Enjoy your potato."
    else:
        return f"{name} scored {score}. Naughty... but there's still time!"


def fruitcake_rating(age_in_years):
    """Rate a fruitcake based on how old it is."""
    if age_in_years < 1:
        return "Fresh! Still technically food."
    elif age_in_years < 10:
        return "Vintage. Good for a doorstop."
    elif age_in_years < 50:
        return "Antique. It has been passed down for generations. Nobody has eaten it."
    else:
        return "Fossil. Please donate to a museum."


def cookie_math(cookies, people):
    """Split cookies evenly and report the leftovers (which you obviously eat)."""
    each = cookies // people
    leftover = cookies % people
    return f"Everyone gets {each} cookies. You 'accidentally' eat the other {leftover}."


# ----- Art department -----
def snowman(height=3):
    """Return a text snowman with `height` snowballs."""
    lines = ["  _===_  ", "  (o o)  "]
    for i in range(height - 1):
        lines.append(" (  :  ) ")
    return "\n".join(lines)


def tree(height=4):
    """Return a text holiday tree that is `height` rows tall."""
    lines = []
    for row in range(height):
        spaces = " " * (height - row - 1)
        stars = "*" * (2 * row + 1)
        lines.append(spaces + stars)
    lines.append(" " * (height - 1) + "|")
    return "\n".join(lines)


# ----- Only runs when you run THIS file directly -----
# It does NOT run when another file imports holiday_tools.
# (Try both and see what happens!)
if __name__ == "__main__":
    print("You ran holiday_tools.py directly! Sneaky.")
    print(greet("Tester"))
    print(elf_excuse())
    print(ugly_sweater())
    print(tree(5))
