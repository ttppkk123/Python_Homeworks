# ამოცანა 1 ----------------------------------

persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    name = input("Enter your name: ").lower()

    if name == "stop":
        break

    name = name.capitalize()

    name_found = False

    for person in persons:
        if (person[0] == name):
            name_found = True
            break

    if name_found == False:
        print(f"{name} is not in the list")
        continue

    last_name = input("Enter your last name: ").lower()
    
    if last_name == "stop":
        break
    
    last_name = last_name.capitalize()

    last_name_found = False
    for person in persons:
        if (person[0] == name and last_name == person[1]):
            last_name_found = True
            print(f"{name} {last_name} is {person[2]} years old")
            break

    if last_name_found == False:
        print(f"{name} {last_name} is not in the list")


# ამოცანა 2 ----------------------------------

word1 = set(input("Enter the first word: ").lower())
word2 = set(input("Enter the second word: ").lower())

print("Common symbols: ", word1.intersection(word2))
print("Different symbols: ", word1.symmetric_difference(word2))
print("All symbols: ", word1.union(word2))
