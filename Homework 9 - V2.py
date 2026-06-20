# ამოცანა 1 ----------------------------------

def make_total(count=5):
    total = 0
    for i in range(count):
        number = int(input("Enter number: "))
        total += number
    return total

print(f"The sum is: {make_total(7)}")


# ამოცანა 2 ----------------------------------

def sort_numbers(*args):
    odd_numbers, even_numbers = [], []
    for number in args:
        if number % 2 == 0:
            even_numbers.append(number)
        elif number % 2 != 0:
            odd_numbers.append(number)
    return odd_numbers, even_numbers

number_list = (1, 2, 3, 4, 5, 6, 7, 8)

odd, even = sort_numbers(*number_list)

print("Odd numbers: ", odd)
print("Even numbers: ", even)


# ამოცანა 3 ----------------------------------

def word_count(text):
    output = {}
    words = text.split()
    for word in words:
        if (word.lower() in output):
            output[word.lower()] += 1
        else:
            output[word.lower()] = 1
        
    return output

text_input = input("Enter text : ")

print(word_count(text_input))