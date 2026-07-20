Menu_prompt= "\nEnter 'a' to add Movie, 'l' to see your movies, 'f' to find your movie by title, 'q' to quit : "
Movies= []


def add_movie():
    Title =input("Enter Movie Title :")
    Director= input("Enter Movie Director : ")
    year=input("Enter the year of release ")

    Movies.append({
    'Title': Title,
    'Director': Director,
    'year ': year
    })


def show_movies():
    for movie in Movies:
        print_movie(movie)


def print_movie(movie):
    print(f"Title : {movie['Title']}") 
    print(f"Director : {movie['Director']}") 
    print(f"Release year  : {movie['year']}") 


def find_movies():
    search_title = input("Enter movie title you're looking for : ")

    for movie in Movies:
        if movie["Title"] == search_title:
            print_movie(movie)


def menu():
    selection= input(Menu_prompt)
    while selection != 'q':
        if selection =='a':
            add_movie()
        elif selection == "l":
            show_movies()
        elif selection == "f":
            find_movies()
        else:
            print("Unknown command ")
        selection=input(Menu_prompt)

menu()
