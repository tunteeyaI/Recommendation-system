from colorama import Fore,Style,init
import random
#initialize colorama
init(autoreset=True)
#a list of movies
movies={
    "Horror" :["Chucky", "Annabelle", "It Follows", "Get Out", "The Conjuring"],
    "Anime" :["My Neighbor Totoro", "Jujutsu Kaisen", "Akira", "Princess Mononoke", "Grave of fireflies"],
    "Action" :["Flightplan", "Equalizer 2", "Bad Boys", "The Equalizer 1", "Equalizer 3"]
}
genres=list(movies.keys())
#welcome statement
print(Fore.BLUE+"📹Welcome to the movie Recommendation System.\n")
name=input("What is your name?")
print(Fore.LIGHTBLACK_EX+f"Hi {name},Let's find a movie for you!")
while True:
    print(Fore.LIGHTCYAN_EX+"Avaliable genres")
    for genre in movies:
        print("(❁´◡`❁)",genre)
        choice=input(Fore.LIGHTYELLOW_EX+"\n Enter the category:")
        if choice not in movies:
            print("Categroy not found.")
            continue
        movie=random.choice(movies[choice])
        print(Fore.RED+f"🍿Recommeded Movie:{movie}")
        again=input("Type stop to exit or press enter for another recommendation.")
        if again.lower()=="stop":
            break