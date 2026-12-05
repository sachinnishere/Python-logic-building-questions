# collecting information

full_name = input("enter your full name: ")
favorite_word = input("enter your favorite word: ")
birth_year = int(input("enter your birth year: "))

# string operations, using full name

first_character_capitalized = full_name.capitalize()
character_count = len(full_name)
modified_name = full_name.replace(" ", "_")
first_three_characters = full_name[:3]

# string operations, using fav word

favorite_word_length = len(favorite_word)
a_appearance = favorite_word.count("a")
endswith_s = favorite_word.endswith("s")

# generating username

username = modified_name + "_" + favorite_word + "_" + str(birth_year)

# printing statements

print()

print("full name:", full_name)
print("favorite word:", favorite_word)
print("birth year:", birth_year)

print()

print("capitalizing first character:", first_character_capitalized)
print("character count:", character_count)
print("modified name:", modified_name)
print("first three characters:", first_three_characters)

print()

print("favorite word length:", favorite_word_length)
print("how many times 'a' appeared:", a_appearance)
print("checking if favorite word ends with 's':", endswith_s)

print()

print("final username:", username)