from repositories.hotel_repository import HotelRepository
from services.booking_service import BookingService
from services.admin_service import AdminService


class HotelController:
    def __init__(self):
        self.repository = HotelRepository()
        self.booking_service = BookingService()
        self.admin_service = AdminService()

    def display_rooms(self):
        return self.repository.get_all_rooms()

    def display_reservations(self):
        return self.repository.get_all_reservations()

    def check_room_availability(self, room_id, check_in, check_out, guest_count):
        return self.booking_service.check_availability(
            room_id, check_in, check_out, guest_count
        )

    def make_reservation(self, full_name, phone, email, room_id,
                         check_in, check_out, guest_count):
        return self.booking_service.create_reservation(
            full_name, phone, email, room_id,
            check_in, check_out, guest_count
        )

    def cancel_reservation(self, reservation_id):
        return self.booking_service.cancel_reservation(reservation_id)

    def admin_login(self, username, password):
        return self.admin_service.login(username, password)

    def add_room(self, room_number, room_type, capacity, price):
        return self.admin_service.add_room(
            room_number, room_type, capacity, price
        )
