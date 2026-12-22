import os
import tempfile
import unittest

import database.connection as db
from services.booking_service import BookingService
from repositories.hotel_repository import HotelRepository


class HotelSystemTests(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_db_path = db.DB_PATH
        db.DB_PATH = os.path.join(self.temp_dir.name, "test.db")

        db.initialize_database()

        self.repository = HotelRepository()
        self.booking = BookingService()

        self.room_id = self.repository.add_room(
            "201", "Double", 2, 150000
        )

    def tearDown(self):
        db.DB_PATH = self.original_db_path
        self.temp_dir.cleanup()

    def test_cost_calculation(self):
        cost = self.booking.calculate_cost(
            150000, "2027-01-01", "2027-01-04"
        )
        self.assertEqual(cost, 450000)

    def test_successful_reservation(self):
        reservation_id = self.booking.create_reservation(
            "Test Guest",
            "09120000000",
            "test@example.com",
            self.room_id,
            "2027-01-01",
            "2027-01-04",
            2
        )

        self.assertGreater(reservation_id, 0)

    def test_overlapping_reservation_is_rejected(self):
        self.booking.create_reservation(
            "First Guest", "09120000001", None,
            self.room_id, "2027-01-01", "2027-01-04", 2
        )

        with self.assertRaises(ValueError):
            self.booking.create_reservation(
                "Second Guest", "09120000002", None,
                self.room_id, "2027-01-03", "2027-01-05", 1
            )

    def test_invalid_date_range(self):
        with self.assertRaises(ValueError):
            self.booking.check_availability(
                self.room_id, "2027-01-05", "2027-01-01", 1
            )

    def test_room_capacity(self):
        with self.assertRaises(ValueError):
            self.booking.check_availability(
                self.room_id, "2027-01-01", "2027-01-03", 3
            )

    def test_cancel_reservation(self):
        reservation_id = self.booking.create_reservation(
            "Cancel Guest", "09120000003", None,
            self.room_id, "2027-01-01", "2027-01-03", 1
        )

        result = self.booking.cancel_reservation(reservation_id)
        self.assertTrue(result)

        reservations = self.repository.get_all_reservations()
        self.assertEqual(reservations[0]["status"], "Cancelled")


if __name__ == "__main__":
    unittest.main()
