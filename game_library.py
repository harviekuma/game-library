# My Game Library Manager

games = {
    "soul like": "Elden Ring",
    "cozy": "Dave the Diver",
    "heroes shooter": "Marvel Rivals",
    "favorite": "Marathon 2026"
}
def view_all_games():
    print("\n--- Your Game Library ---")
    for genre, title in games.items():
        print(f"{genre}: {title}")
    print("------------------------")

def add_game(genre, title):
    games[genre] = title
    print(f"\n{title} added to your library!")

def find_by_genre(genre):
    if genre in games:
        print(f"\nYour {genre} game is: {games[genre]}")
    else:
        print(f"\nNo game found for genre: {genre}")
def main_menu():
    print("\n=== Game Library Manager ===")
    print("1. View all games")
    print("2. Add a game")
    print("3. Find game by genre")
    print("4. Quit")
def run():
    print("Welcome to your Game Library!")
    
    while True:
        main_menu()
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == "1":
            view_all_games()
        elif choice == "2":
            genre = input("Enter genre: ")
            title = input("Enter game title: ")
            add_game(genre, title)
        elif choice == "3":
            genre = input("Enter genre to search: ")
            find_by_genre(genre)
        elif choice == "4":
            print("\nLater!")
            break
        else:
            print("\nInvalid choice, try again")

run()
