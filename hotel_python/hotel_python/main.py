from database.connection import initialize_database
from controllers.hotel_controller import HotelController


initialize_database()
controller = HotelController()


def show_rooms():
    rooms = controller.display_rooms()

    if not rooms:
        print("No rooms registered.")
        return

    print("\n--- Available Rooms ---")
    for room in rooms:
        print(
            f"ID: {room['room_id']} | "
            f"Number: {room['room_number']} | "
            f"Type: {room['room_type']} | "
            f"Capacity: {room['capacity']} | "
            f"Price per night: {room['price_per_night']}"
        )


def make_reservation():
    show_rooms()

    try:
        full_name = input("Guest full name: ")
        phone = input("Phone: ")
        email = input("Email (optional): ") or None
        room_id = int(input("Room ID: "))
        check_in = input("Check-in (YYYY-MM-DD): ")
        check_out = input("Check-out (YYYY-MM-DD): ")
        guest_count = int(input("Number of guests: "))

        reservation_id = controller.make_reservation(
            full_name, phone, email, room_id,
            check_in, check_out, guest_count
        )

        print(f"\nReservation successful! ID: {reservation_id}")

    except (ValueError, TypeError) as error:
        print(f"Error: {error}")


def show_reservations():
    reservations = controller.display_reservations()

    if not reservations:
        print("No reservations found.")
        return

    print("\n--- Reservations ---")
    for reservation in reservations:
        print(
            f"ID: {reservation['reservation_id']} | "
            f"Guest: {reservation['full_name']} | "
            f"Room: {reservation['room_number']} | "
            f"Check-in: {reservation['check_in']} | "
            f"Check-out: {reservation['check_out']} | "
            f"Cost: {reservation['total_cost']} | "
            f"Status: {reservation['status']}"
        )


def admin_menu():
    print("\n--- Admin Login ---")
    username = input("Username: ")
    password = input("Password: ")

    if not controller.admin_login(username, password):
        print("Invalid username or password.")
        return

    print("Login successful!")

    while True:
        print("\n1. Add Room")
        print("2. View Reservations")
        print("3. Cancel Reservation")
        print("0. Logout")

        choice = input("Choose: ")

        if choice == "1":
            try:
                number = input("Room number: ")
                room_type = input("Room type: ")
                capacity = int(input("Capacity: "))
                price = float(input("Price per night: "))

                room_id = controller.add_room(
                    number, room_type, capacity, price
                )
                print(f"Room added successfully! ID: {room_id}")

            except (ValueError, TypeError) as error:
                print(f"Error: {error}")

        elif choice == "2":
            show_reservations()

        elif choice == "3":
            try:
                reservation_id = int(input("Reservation ID: "))
                if controller.cancel_reservation(reservation_id):
                    print("Reservation cancelled.")
                else:
                    print("Reservation not found or already cancelled.")
            except ValueError:
                print("Invalid reservation ID.")

        elif choice == "0":
            break

        else:
            print("Invalid choice.")


def main():
    print("=== Hotel Reservation System ===")

    if not controller.admin_service.repository.get_admin("admin"):
        controller.admin_service.create_admin("admin", "admin123")
        print("Default admin created: admin / admin123")

    while True:
        print("\n1. Display Rooms")
        print("2. Check Room Availability")
        print("3. Make Reservation")
        print("4. Admin Panel")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_rooms()

        elif choice == "2":
            try:
                show_rooms()
                room_id = int(input("Room ID: "))
                check_in = input("Check-in (YYYY-MM-DD): ")
                check_out = input("Check-out (YYYY-MM-DD): ")
                guests = int(input("Number of guests: "))

                available = controller.check_room_availability(
                    room_id, check_in, check_out, guests
                )

                print("Room is available." if available else "Room is not available.")

            except (ValueError, TypeError) as error:
                print(f"Error: {error}")

        elif choice == "3":
            make_reservation()

        elif choice == "4":
            admin_menu()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
