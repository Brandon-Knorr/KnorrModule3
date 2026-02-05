#Brandon Knorr
# Mod 3 Lab 1
# 2/24

# Loops repeat stuff

# while loops are if statements that repeat so long as the condition is true

# initialization statement 
#   -used to set up a counter value


current_number = 0
user_choice = int(input('\nselect a number\n\t1. Add\n\t2. subtract\n\t3. exit\n\tSelection: '))


while user_choice != 3:
    if user_choice == 1:
        current_number += 1
    elif user_choice == 2:
        current_number -= 1
    else:
        print('please learn to read')

    print(f'the current number is: {current_number}')


    user_choice = int(input('\nselect a number\n\t1. Add\n\t2. subtract\n\t3. exit\n\tSelection'))

