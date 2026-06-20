# ამოცანა 1 ----------------------------------

import csv

def save_names(count):

    with open("names.csv", "w", newline="") as file:
        fieldnames = ["ID", "first_name", "last_name", "age"]
        writer = csv.DictWriter (file, fieldnames)
    
        for i in range(0,count):
            first_name = input("Input name: ")
            last_name = input("Input last name: ")

            while (True):
                try:
                    age = int(input("Input age: "))
                    break
                except ValueError:
                    print("Age should be integer!")

            writer.writerow({
                "ID": i+1,
                "first_name": first_name,
                "last_name": last_name,
                "age": age
            })

print(save_names(3))


# ამოცანა 2 ----------------------------------

import csv

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader (file)

    fieldnames = reader.fieldnames

    with open("failed_students.csv", "w", newline="") as failed:
        with open("passed_students.csv", "w", newline="") as passed:
            failed_writer = csv.DictWriter(failed, fieldnames)
            passed_writer = csv.DictWriter(passed, fieldnames)

            failed_writer. writeheader()
            passed_writer. writeheader()

            for student in reader:
                grade = int(student["Grade"])

                if grade > 50:
                    passed_writer.writerow(student)
                elif grade <= 50:
                    failed_writer.writerow(student)
