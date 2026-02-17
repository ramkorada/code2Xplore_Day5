package_weights = [4, 18, 70, -2, 30, 55, 0]

student_name = "Sirisha"
name_without_spaces = ""

for letter in student_name:
    if letter != " ":
        name_without_spaces = name_without_spaces + letter

name_length = len(name_without_spaces)
pli_value = name_length % 3

very_light = []
normal_load = []
heavy_load = []
overload = []
invalid_entries = []

for weight in package_weights:
    if weight < 0:
        invalid_entries = invalid_entries + [weight]
    elif weight <= 5:
        very_light = very_light + [weight]
    elif weight <= 25:
        normal_load = normal_load + [weight]
    elif weight <= 60:
        heavy_load = heavy_load + [weight]
    else:
        overload = overload + [weight]

valid_package_count = 0
for weight in package_weights:
    if weight >= 0:
        valid_package_count = valid_package_count + 1

affected_package_count = 0

if pli_value == 0:
    for pkg in overload:
        invalid_entries.append(pkg)
        affected_package_count = affected_package_count + 1
    overload = []

elif pli_value == 1:
    affected_package_count = len(very_light)
    very_light = []

elif pli_value == 2:
    affected_package_count = len(very_light) + len(overload)
    very_light = []
    overload = []

print("Name Length (L):", name_length)
print("PLI Value:", pli_value)
print("Total Valid Packages:", valid_package_count)
print("Packages Affected by PLI:", affected_package_count)

print("\nFinal Loading Report")
print("Very Light Packages:", very_light)
print("Normal Packages:", normal_load)
print("Heavy Packages:", heavy_load)
print("Overloaded Packages:", overload)
print("Invalid Packages:", invalid_entries)
