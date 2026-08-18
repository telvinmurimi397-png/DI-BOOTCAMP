# 1. Print all values in the list one by one
lst1 = [1, 2, 3, 4]
for val in lst1:
    print(val)

# 2. Print all values in the list multiplied by 20
for val in lst1:
    print(val * 20)

# 3. Return a new list with only the first letter of each name
names = ["Elie", "Tim", "Matt"]
first_letters = [name[0] for name in names]

# 4. Return a new list with all the even values
evens = [x for x in [1, 2, 3, 4, 5, 6] if x % 2 == 0]

# 5. Return a new list with values present in both lists
list_a = [1, 2, 3, 4]
list_b = [3, 4, 5, 6]
intersection = [x for x in list_a if x in list_b]

# 6. Return a new list with each word reversed and in lowercase
reversed_words = [word[::-1].lower() for word in ["Elie", "Tim", "Matt"]]

# 7. Return a new list of letters present in both strings
str1 = "first"
str2 = "third"
common_letters = [char for char in str1 if char in str2]

# 8. Return numbers between 1 and 100 divisible by 12
div_by_12 = [x for x in range(1, 101) if x % 12 == 0]

# 9. Return a list with all vowels removed from "amazing"
no_vowels = [char for char in "amazing" if char not in "aeiou"]

# 10. Generate a 3x3 nested list containing [0, 1, 2]
nested_3x3 = [[i for i in range(3)] for _ in range(3)]

# 11. Generate a 10x10 nested list containing [0..9]
nested_10x10 = [[i for i in range(10)] for _ in range(10)]