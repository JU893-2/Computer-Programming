# part 1 - setting up the star dictionary

stars = {
    "Sun": {"x": 0.0, "y": 0.0, "z": 0.0, "luminosity": 1.0, "mass": 1.0},
    "Sirius": {"x": -1.6, "y": 8.1, "z": -2.5, "luminosity": 25.4, "mass": 2.06},
    "Vega": {"x": 7.2, "y": -4.5, "z": 25.3, "luminosity": 40.0, "mass": 2.14},
    "Proxima Centauri": {"x": 1.6, "y": -3.8, "z": -1.2, "luminosity": 0.0017, "mass": 0.12},
    "Betelgeuse": {"x": 88.0, "y": -120.0, "z": 45.0, "luminosity": 100000.0, "mass": 16.5}
}

print(len(stars))
print(stars["Sirius"]["mass"])
print(f"Vega is at ({stars['Vega']['x']}, {stars['Vega']['y']}, {stars['Vega']['z']})")

# part 2 - math time: average mass and brightest star

total_mass = 0
for name in stars:
    print(f"{name}: mass {stars[name]['mass']}, luminosity {stars[name]['luminosity']}")
    total_mass = total_mass + stars[name]["mass"]

average_mass = total_mass / len(stars)
print("Average mass:", average_mass)

brightest_star = ""
highest_luminosity = 0.0

for name in stars:
    if stars[name]["luminosity"] > highest_luminosity:
        highest_luminosity = stars[name]["luminosity"]
        brightest_star = name

print("Brightest star:", brightest_star)

# part 3 - searching and editing the star map

search_name = input("Enter a star name to search: ").strip().title()

if search_name in stars:
    print(stars[search_name])
else:
    print("Star not found.")

stars["Proxima Centauri"]["mass"] = 0.122
stars["Alpha Centauri"] = {"x": 1.3, "y": -3.5, "z": -1.0, "luminosity": 1.51, "mass": 1.1}

del stars["Sun"]
print(len(stars))

total_mass = 0
for name in stars:
    total_mass = total_mass + stars[name]["mass"]

average_mass = total_mass / len(stars)
print("Average mass:", average_mass)

# part 4 - observation log list

observation_log = [
    {"star": "Sirius", "night": 1, "clear_sky": True},
    {"star": "Vega", "night": 2, "clear_sky": True},
    {"star": "Betelgeuse", "night": 3, "clear_sky": False}
]

for entry in observation_log:
    print(f"Night {entry['night']}: {entry['star']} (clear sky: {entry['clear_sky']})")
    print("Mass:", stars[entry["star"]]["mass"])

new_star = input("Enter a star name for a new observation log: ").strip().title()
new_entry = {"star": new_star, "night": 4, "clear_sky": True}
observation_log.append(new_entry)
print(len(observation_log))