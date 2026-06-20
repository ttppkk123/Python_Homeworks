# ამოცანა 1 ----------------------------------

def uppercase_letters(text):
    count = 0
    for i in text:
        if i.isupper():
            count +=1
    return count, text.upper()

text_input = input("Enter text: ")

uppercase_count, text_output = uppercase_letters(text_input)
print(f"Number of uppercase letters: {uppercase_count}")
print(f"Text in uppercase: {text_output}")


# ამოცანა 2 ----------------------------------

def snakecase_conversion(text):
    snake_case = ""
    for letter in text:
        if letter.isupper():
            snake_case = snake_case + "_" + letter.lower()
        else: snake_case += letter
            
    return snake_case

text_input = input("Enter text in camel case: ")

text_output = snakecase_conversion(text_input)
print(f"Text in snake case: {text_output}")
