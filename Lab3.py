# Brandon Knorr
# Mod 3 Lab 3
# 2/24

def loop_letters(text):
    for letter in text:
        print(letter)

def loop_numbers(start, end):
    for number in range(start, end + 1):
        print(number)

def loop_list(items):
    for item in items:
        print(item)

print("--- Loop Letters ---")
loop_letters("Hello")

print("--- Loop Numbers ---")
loop_numbers(1, 5)

print("--- Loop List ---")
loop_list(["apple", "banana", "cherry"])