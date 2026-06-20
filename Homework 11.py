# ამოცანა 1 ----------------------------------

counter = 1

with open("names.txt", "w") as file:
    while True:
        first_name = input("Enter your first name: ")

        if first_name.lower() == "stop":
            break

        last_name = input("Enter your last name: ")

        file.write(f"{counter}. {first_name} {last_name}\n")
        counter += 1

print("Data saved to", "names.txt")

# ამოცანა 2 ----------------------------------

with open("persons.txt", "r") as file:
    with open("output1.txt", "w") as output1:
        with open("output2.txt", "w") as output2:

            for line in file:
                name, age, city = line.split(",")

                age = int(age)

                if age < 50:
                    output1.write(line)
                elif age > 50:
                    output2.write(line)
