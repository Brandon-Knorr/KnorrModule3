# Brandon Knorr
# Mod 3 Lab 4
# 2/24

# Genre Tracker
from input_helper import get_int

genres = []
SPECIAL_GENRE = "Rap"
SPECIAL_MESSAGE = "Yea Buddy!"

def get_genres():
    while True:
        genre = input("Enter a genre (END to exit): ")
        if genre.upper() == "END":
            break
        genres.append(genre)

def list_genres():
    if len(genres) == 0:
        print("No genres added yet.")
        return
    
    print(f"\nYou like {len(genres)} genres. Here they are:")
    for i, genre in enumerate(genres, 1):
        if genre.lower() == SPECIAL_GENRE.lower():
            print(f"\t{SPECIAL_MESSAGE}")
        else:
            print(f"\t{i}. {genre}")

def display_menu():
    print("\nMusic Taste:")
    print("\t1. Get Genres")
    print("\t2. List Genres")
    print("\t3. Exit")

while True:
    display_menu()
    choice = get_int("Enter your choice: ")
    
    if choice == 1:
        get_genres()
    elif choice == 2:
        list_genres()
    elif choice == 3:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
