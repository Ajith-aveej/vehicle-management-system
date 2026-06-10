from src.database import get_connection

class Booking:

    @staticmethod
    def book_ticket(user_id, movie_id, seats):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT available_seats FROM movies WHERE movie_id=%s",
            (movie_id,)
        )
        result = cur.fetchone()

        if not result or result[0] < seats:
            print("❌ Not enough seats available")
            conn.close()
            return

        cur.execute(
            "INSERT INTO bookings (user_id, movie_id, seats_booked) VALUES (%s,%s,%s)",
            (user_id, movie_id, seats)
        )

        cur.execute(
            "UPDATE movies SET available_seats = available_seats - %s WHERE movie_id=%s",
            (seats, movie_id)
        )

        conn.commit()
        conn.close()
        print("🎟️ Ticket booked successfully")

    @staticmethod
    def cancel_booking(booking_id):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT movie_id, seats_booked FROM bookings WHERE booking_id=%s",
            (booking_id,)
        )
        booking = cur.fetchone()

        if not booking:
            print("❌ Booking not found")
            conn.close()
            return

        movie_id, seats = booking

        cur.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))
        cur.execute(
            "UPDATE movies SET available_seats = available_seats + %s WHERE movie_id=%s",
            (seats, movie_id)
        )

        conn.commit()
        conn.close()
        print("❌ Booking cancelled")

    @staticmethod
    def view_bookings(user_id):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT b.booking_id, m.title, b.seats_booked, b.booking_time
            FROM bookings b
            JOIN movies m ON b.movie_id = m.movie_id
            WHERE b.user_id=%s
        """, (user_id,))
        data = cur.fetchall()
        conn.close()
        return data
