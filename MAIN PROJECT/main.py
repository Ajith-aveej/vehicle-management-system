from src.admin import Admin
from src.user import User
from src.bookings import Booking

while True:
    print("""
1. Register User
2. View Movies
3. Book Ticket
4. Cancel Booking
5. View My Bookings
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        User.register_user(name, email)

    elif choice == "2":
        movies = Admin.view_movies()
        for m in movies:
            print(m)

    elif choice == "3":
        email = input("Email: ")
        user = User.get_user(email)
        if user:
            movie_id = int(input("Movie ID: "))
            seats = int(input("Seats: "))
            Booking.book_ticket(user[0], movie_id, seats)
        else:
            print("❌ User not found")

    elif choice == "4":
        booking_id = int(input("Booking ID: "))
        Booking.cancel_booking(booking_id)

    elif choice == "5":
        email = input("Email: ")
        user = User.get_user(email)
        if user:
            bookings = Booking.view_bookings(user[0])
            for b in bookings:
                print(b)
        else:
            print("❌ User not found")

    elif choice == "6":
        print("👋 Thank you!")
        break
