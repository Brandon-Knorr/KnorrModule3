# Brandon Knorr
# Mod 3 Lab 2
# 2/24

# modules are another code file

import random

def get_random_number():
    bot = int(input('please enter a bottom number: '))
    top = int(input(f'please enter a number greater than {bot}: '))

    while bot >= top:
        top = int(input(f'please enter a number greater than {bot}: '))

    return random.randint(bot, top)

random_number = get_random_number()
user_guess = int(input('guess a number: '))

while random_number != user_guess:
    if user_guess > random_number:
        print(f'{user_guess} is too high')
    elif user_guess < random_number:
        print(f'{user_guess} is too low')
    user_guess = int(input('guess a number: '))

print(f'good job {user_guess} is correct!')

        
