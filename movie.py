class Movie:
    def __init__(self, movie_id, title, director, release_year, genre):
        self.movie_id = movie_id
        self.title = title
        self.director = director
        self.release_year = release_year
        self.genre = genre

    def __str__(self):
        return (f"ID: {self.movie_id} | Title: {self.title} | Director: {self.director} | "
                f"Year: {self.release_year} | Genre: {self.genre}")


class MovieManager:
    def __init__(self):
        self.movies = {}

    def add_movie(self):
        movie_id = input("Enter movie ID: ").strip()
        if movie_id in self.movies:
            print("Movie ID already exists!")
            return

        title = input("Enter movie title: ").strip()
        director = input("Enter director: ").strip()
        try:
            release_year = int(input("Enter release year: ").strip())
        except ValueError:
            print("Release year must be a number.")
            return

        genre = input("Enter genre: ").strip()

        self.movies[movie_id] = Movie(movie_id, title, director, release_year, genre)
        print("Movie added successfully!")

    def view_movies(self):
        if not self.movies:
            print("No movies in the collection.")
        else:
            print("Movie Collection:")
            for movie in self.movies.values():
                print(movie)

    def search_movie(self):
        keyword = input("Enter title to search: ").strip().lower()
        found = [m for m in self.movies.values() if keyword in m.title.lower()]
        if found:
            print("Search Results:")
            for movie in found:
                print(movie)
        else:
            print("No movie found with that title.")

    def update_movie(self):
        movie_id = input("Enter movie ID to update: ").strip()
        if movie_id not in self.movies:
            print("Movie ID not found.")
            return

        movie = self.movies[movie_id]
        print("Leave field empty to keep current value.")

        title = input(f"New title (current: {movie.title}): ").strip()
        director = input(f"New director (current: {movie.director}): ").strip()
        year_input = input(f"New release year (current: {movie.release_year}): ").strip()
        genre = input(f"New genre (current: {movie.genre}): ").strip()

        if title:
            movie.title = title
        if director:
            movie.director = director
        if year_input:
            try:
                movie.release_year = int(year_input)
            except ValueError:
                print("Invalid year. Keeping old value.")
        if genre:
            movie.genre = genre

        print("Movie updated successfully!")

    def delete_movie(self):
        movie_id = input("Enter movie ID to delete: ").strip()
        if movie_id in self.movies:
            del self.movies[movie_id]
            print("Movie deleted.")
        else:
            print("Movie ID not found.")


def main():
    manager = MovieManager()

    while True:
        print("--- Movie Manager Menu ---")
        print("1. Add Movie")
        print("2. View All Movies")
        print("3. Search Movie by Title")
        print("4. Update Movie")
        print("5. Delete Movie")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            manager.add_movie()
        elif choice == '2':
            manager.view_movies()
        elif choice == '3':
            manager.search_movie()
        elif choice == '4':
            manager.update_movie()
        elif choice == '5':
            manager.delete_movie()
        elif choice == '6':
            print("Exiting Movie Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number between 1 and 6.")


if __name__ == "__main__":
    main()