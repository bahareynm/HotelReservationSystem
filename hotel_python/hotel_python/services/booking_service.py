from datetime import datetime
import sqlite3

from repositories.hotel_repository import HotelRepository


class BookingService:
    def __init__(self):
        self.repository = HotelRepository()

    def calculate_cost(self, price_per_night, check_in, check_out):
        start = datetime.strptime(check_in, "%Y-%m-%d").date()
        end = datetime.strptime(check_out, "%Y-%m-%d").date()

        nights = (end - start).days
        if nights <= 0:
            raise ValueError("Check-out must be after check-in.")

        return nights * price_per_night

    def check_availability(self, room_id, check_in, check_out, guest_count):
        try:
            start = datetime.strptime(check_in, "%Y-%m-%d").date()
            end = datetime.strptime(check_out, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Dates must use YYYY-MM-DD format.")

        if end <= start:
            raise ValueError("Check-out must be after check-in.")

        room = self.repository.get_room_by_id(room_id)

        if room is None:
            raise ValueError("Room not found.")

        if guest_count <= 0 or guest_count > room["capacity"]:
            raise ValueError("Invalid guest count for this room.")

        return self.repository.is_room_available(
            room_id, check_in, check_out
        )

    def create_reservation(self, full_name, phone, email, room_id,
                           check_in, check_out, guest_count):
        if not full_name.strip() or not phone.strip():
            raise ValueError("Name and phone are required.")

        room = self.repository.get_room_by_id(room_id)

        if room is None:
            raise ValueError("Room not found.")

        if not self.check_availability(
            room_id, check_in, check_out, guest_count
        ):
            raise ValueError("Room is not available for these dates.")

        guest = self.repository.get_guest_by_phone(phone.strip())

        if guest is None:
            try:
                guest_id = self.repository.add_guest(
                    full_name.strip(), phone.strip(), email
                )
            except sqlite3.IntegrityError:
                guest = self.repository.get_guest_by_phone(phone.strip())
                if guest is None:
                    raise
                guest_id = guest["guest_id"]
        else:
            guest_id = guest["guest_id"]

        total_cost = self.calculate_cost(
            room["price_per_night"], check_in, check_out
        )

        return self.repository.add_reservation(
            guest_id, room_id, check_in, check_out,
            guest_count, total_cost
        )

    def cancel_reservation(self, reservation_id):
        return self.repository.cancel_reservation(reservation_id)
