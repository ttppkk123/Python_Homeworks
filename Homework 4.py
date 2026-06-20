# ამოცანა 1 ----------------------------------

sentence = input("Enter sentence: ")
word1 = input("Enter word that needs to be replaces: ")
word2 = input("Enter new word: ")

new_sentence = sentence.replace(word1, word2)

print(new_sentence)


# ამოცანა 2 ----------------------------------

sentence = input("Enter sentence: ")

longest_word = ""
current_word = ""

for i in sentence:
    if i != " ":
        current_word += i
    else:
        if len(current_word) > len(longest_word):
            longest_word = current_word
        current_word = ""
    
if len(current_word) > len(longest_word):
    longest_word = current_word

print("Longest word:", longest_word)


# ამოცანა 3 ----------------------------------

word1 = input("Enter first word: ")
word2 = input("Enter second word: ")

word1 = word1.lower()
word2 = word2.lower()

if len(word1) != len(word2):
    print("These words are not anagrams.")
else:
    is_anagram = True

    for i in word1:
        if word1.count(i) != word2.count(i):
            is_anagram = False
            break

    if is_anagram == True:
        print("These words are anagrams.")
    else:
        print("These words are not anagrams.")