import sys
import pandas as pd
languages = ["english", "hindi", "italian", "japanese", "korean", "spanish"]
genres = ["action", "adventure", "animation", "biography", "comedy", "crime", "drama", "family", "fantasy", "horror", "musical", "mystery", "romance", "sci-fi", "sport", "thriller", "war", "western"]
def genre_menu():
    print('''Enter the genre (as int):
        1  : Action 
        2  : Adventure 
        3  : Animation 
        4  : Biography
        5  : Comedy 
        6  : Crime 
        7  : Drama 
        8  : Family 
        9  : Fantasy 
        10 : Horror 
        11 : Musical 
        12 : Mystery 
        13 : Romance
        14 : Sci-fi 
        15 : Sport 
        16 : Thriller 
        17 : War 
        18 : Western''')

def language_menu():
    print('''Enter the language :
        1 : English
        2 : Hindi
        3 : Italian
        4 : Japanese
        5 : Korean
        6 : Spanish''')

def name_input():
    
    name = input("Great! Which movie have you enjoyed recently?").lower()
    filtered_data = data[data["name"].str.lower().str.contains(name)]
    if not filtered_data.empty :
        return filtered_data
    else :
        print("Sorry, no recommendations found.")
        return pd.DataFrame() 

def language_input():
    try:
        lang = int(input("Enter language (number) :"))
    except ValueError:
        print("Invalid input. Try again.")
        return language_input()
    
    if 0<lang<7:
        return languages[lang - 1]
    else :
        return language_input()
    
def genre_lang_input():
    try:
        genre = int(input("Enter Genre (number) :"))
    except ValueError:
        print("Invalid input. Try again.")
        return genre_lang_input()
   
    if 0<genre<19:
        language_menu()
        return genres[genre-1],language_input()
    else :
        print("Invalid input. Try again.")
        return genre_lang_input()

def data_filter(genre  ,lang = None):
    if lang == None :
        recommendation = data[  
        (data["genre"].apply(lambda g: genre in g)) 
        ]   
    else :
        recommendation = data[  
        (data["genre"].apply(lambda g: genre in g))&
        (data["language"].apply(lambda l: lang in l))
        ]    
    if recommendation.empty:
        print("No recommendations found for your selection.")
        return pd.DataFrame()
    return recommendation.sort_values("rating" , ascending=False)

def display_data(data):
    i = 0
    for name in data["name"]:
        if i < 10 :
            print(name.title())
            i += 1
        else:
            choice = (input("want to show more  (y or enter /n) : ")).lower()
            if choice == 'n' :
                return True
            else:
                i = 0
    return False
                
data = pd.read_csv(r"D:\Projects\Codes\Python\dataset.csv")
data["genre"] =data["genre"].apply(lambda x : x.split(', '))

data["language"] = data["language"].apply(lambda x : x.split(', '))

data["rating"] = data["rating"].astype(float)

def ui():
    print('''How would you like me to recommend movies?
    1. Based on a movie you already like
    2. Based on genre, language''')

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input. Try again.")
        return ui()


    
    if choice == 1 :
            movie_data = name_input()
            if not movie_data.empty :
                for i in movie_data["genre"]:
                    for j in i :
                        filtered_data = data_filter(j)
                        stop = display_data(filtered_data)
                        if stop :
                            break
            
    elif choice == 2 :
            genre_menu()
            genre , lang = genre_lang_input()
            recommendation = data_filter(genre , lang)
            display_data(recommendation)
            
    choice = input("Would you like more recommendations based on a different movie or a new genre? : (y/n or enter)")
    if choice == 'y' :
        ui()
    else : 
        print("Thank you , hope you like the recommendations ...")
        print("Exit")

ui()