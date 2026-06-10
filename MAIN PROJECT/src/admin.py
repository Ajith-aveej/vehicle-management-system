from src.database import get_connection

class Admin:

    @staticmethod
    def add_movie(title, genre, show_time, seats):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO movies (title, genre, show_time, available_seats) VALUES (%s,%s,%s,%s)",
            (title, genre, show_time, seats)
        )
        conn.commit()
        conn.close()
        print("✅ Movie added successfully")

    @staticmethod
    def view_movies():
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM movies")
        movies = cur.fetchall()
        conn.close()
        return movies

    @staticmethod
    def update_movie(movie_id, show_time, seats):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "UPDATE movies SET show_time=%s, available_seats=%s WHERE movie_id=%s",
            (show_time, seats, movie_id)
        )
        conn.commit()
        conn.close()
        print("✅ Movie updated")

    @staticmethod
    def delete_movie(movie_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM movies WHERE movie_id=%s", (movie_id,))
        conn.commit()
        conn.close()
        print("❌ Movie deleted")
