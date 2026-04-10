import random

class MovieRecommendationSystem:
    def __init__(self):
        # Dictionary to store movies by genre
        self.movies = {
            "Action": ["Mad Max", "John Wick", "Die Hard", "Avengers", "Gladiator"],
            "Comedy": ["The Mask", "Hangover", "Superbad", "Step Brothers", "Mr. Bean"],
            "Drama": ["Forrest Gump", "The Shawshank Redemption", "Titanic", "Fight Club"],
            "Sci-Fi": ["Inception", "Interstellar", "The Matrix", "Avatar"],
            "Horror": ["The Conjuring", "It", "Annabelle", "The Exorcist"]
        }

    # Display available genres
    def show_genres(self):
        print("\nAvailable Genres:")
        for genre in self.movies:
            print("-", genre)

    # Recommend movies based on genre and count
    def recommend_movies(self):
        self.show_genres()
        genre = input("\nEnter genre: ").title()

        if genre not in self.movies:
            print("❌ Genre not found!")
            return

        try:
            count = int(input("How many recommendations do you want? "))
            movie_list = self.movies[genre]

            if count > len(movie_list):
                print(f"⚠ Only {len(movie_list)} movies available. Showing all.")
                count = len(movie_list)

            recommendations = random.sample(movie_list, count)

            print("\n🎥 Recommended Movies:")
            for movie in recommendations:
                print("✔", movie)

        except ValueError:
            print("❌ Please enter a valid number!")

    # Add a new movie
    def add_movie(self):
        genre = input("\nEnter genre: ").title()
        movie_name = input("Enter movie name: ").title()

        if genre in self.movies:
            self.movies[genre].append(movie_name)
        else:
            self.movies[genre] = [movie_name]

        print(f"✅ '{movie_name}' added to {genre} genre!")

    # Search for a movie
    def search_movie(self):
        movie_name = input("\nEnter movie name to search: ").title()

        for genre, movie_list in self.movies.items():
            if movie_name in movie_list:
                print(f"🎬 '{movie_name}' found in {genre} genre!")
                return

        print("❌ Movie not found!")

    # Menu-driven program
    def run(self):
        while True:
            print("\n===== Movie Recommendation System =====")
            print("1. Get Movie Recommendations")
            print("2. Add a New Movie")
            print("3. Search for a Movie")
            print("4. Exit")

            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                self.recommend_movies()
            elif choice == "2":
                self.add_movie()
            elif choice == "3":
                self.search_movie()
            elif choice == "4":
                print("👋 Thank you for using Movie Recommendation System!")
                break
            else:
                print("❌ Invalid choice! Please try again.")


# Create object and run program
system = MovieRecommendationSystem()
system.run()
