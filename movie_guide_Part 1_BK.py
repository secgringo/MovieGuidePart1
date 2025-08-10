# Bobby Key
# CIS261
# Movie Guide Part 1

def display_menu():
    """
    Function to display the heading and menu choices
    
    Reference the sample screen shot for exact format
    """
    # DONE: Display "The Movie List program" heading
    # DONE: Display "COMMAND MENU" 
    # DONE: Display menu options: list, add, del, exit with descriptions
    print("The Movie List program")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add - Add a movie")
    print("del - Delete a movie")
    print("exit - Exit the program")
    print()


def create_movie_list():
    """
    Function to prepopulate a list with movie titles
    Minimum of three titles must be in the original list
    
    Returns:
        list: List containing initial movie titles
    """
    # DONE: Create and return a list with at least 3 movie titles
    movies_list = ["Back to the Future", "Weird Science",
              "The Breakfast Club", "Top Gun"]
    return movies_list
movies = create_movie_list()


def display_movies(movie_list):
    """
    Function to display all titles in the list
    Use the list as a parameter passed into the function
    
    Args:
        movie_list (list): List of movie titles
    """
    # DONE: Display all movies in the list with numbers
    # Format: "1. Movie Title"
    if len(movie_list) == 0:
        print("There are no movies in the list. \n")
        return
    else:
        i = 1
        for movie in movie_list:
            row = movie
            print(str(i) + ". " + row[0])
            i += 1
        print()


def add_movie(movie_list):
    """
    Function to add a title to the list
    Use the list as a parameter passed into the function
    
    Args:
        movie_list (list): List of movie titles
    """
    # DONE: Prompt user for movie name
    # DONE: Add movie to the list
    # DONE: Display confirmation message
    # DONE: Display the updated list
    name = input("Name: ")
    movie = []
    movie.append(name)
    movie_list.append(movie)
    print(movie[0] + " was added. \n")



def delete_movie(movie_list):
    """
    Function to delete a title from the list
    Use the list as a parameter passed into the function
    If user enters invalid number, display a message
    
    Args:
        movie_list (list): List of movie titles
    """
    # DONE: Prompt user for movie number to delete
    # DONE: Validate the number (check if it's valid for the list)
    # DONE: If valid, remove movie and display confirmation
    # DONE: If invalid, display error message  
    # DONE: Display the updated list (if deletion was successful)
    number = int(input("Number: "))
    if number < 1 or number > len(movie_list):
        print("Invalid movie number. \n")
    else:
        movie = movie_list.pop(number-1)
        print(movie[0] + " was deleted. \n")

def main():
    """
    Main program function
    """
    # DONE: Call display_menu function
    # DONE: Call create_movie_list function to get initial list
    movie_list = [["Back to the Future"],
                  ["Weird Science"],
                  ["The Breakfast Club"],
                  ["Top Gun"]]
    
    display_menu()
    # Main program loop
    # DONE: Prompt user for command
    # DONE: Use if/elif statements to handle each command:
    # - "list": call display_movies function
    # - "add": call add_movie function  
    # - "del": call delete_movie function
    # - invalid command: display error message
    # - "exit": break from loop
    # Display goodbye message    
    while True:
        command = input("Command: ")
        if command == "list":
            display_movies(movie_list)
        elif command == "add":
            add_movie(movie_list)
        elif command == "del":
            delete_movie(movie_list)
        elif command == "exit":
            break 
        else:
            print("Not a valid command. Please try again. \n")
        
    print("Bye!") 
    print("Press any key to continue . . .")
    input()


if __name__ == "__main__":
    main()