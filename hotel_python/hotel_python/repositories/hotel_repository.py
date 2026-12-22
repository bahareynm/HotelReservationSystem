from database.connection import get_connection


class HotelRepository:

    # ---------- Guests ----------

    def add_guest(self, full_name, phone, email=None):
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO Guests (full_name, phone, email) VALUES (?, ?, ?)",
                (full_name, phone, email)
            )
            return cursor.lastrowid

    def get_guest_by_phone(self, phone):
        with get_connection() as conn:
            return conn.execute(
                "SELECT * FROM Guests WHERE phone = ?", (phone,)
            ).fetchone()

    # ---------- Rooms ----------

    def add_room(self, room_number, room_type, capacity, price):
        with get_connection() as conn:
            cursor = conn.execute(
                """INSERT INTO Rooms
                (room_number, room_type, capacity, price_per_night)
                VALUES (?, ?, ?, ?)""",
                (room_number, room_type, capacity, price)
            )
            return cursor.lastrowid

    def get_all_rooms(self):
        with get_connection() as conn:
            return conn.execute(
                "SELECT * FROM Rooms ORDER BY room_number"
            ).fetchall()

    def get_room_by_id(self, room_id):
        with get_connection() as conn:
            return conn.execute(
                "SELECT * FROM Rooms WHERE room_id = ?", (room_id,)
            ).fetchone()

    # ---------- Reservations ----------

    def is_room_available(self, room_id, check_in, check_out):
        with get_connection() as conn:
            reservation = conn.execute(
                """
                SELECT reservation_id FROM Reservations
                WHERE room_id = ?
                AND status = 'Confirmed'
                AND check_in < ?
                AND check_out > ?
                """,
                (room_id, check_out, check_in)
            ).fetchone()

            return reservation is None

    def add_reservation(self, guest_id, room_id, check_in, check_out,
                        guest_count, total_cost):
        with get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO Reservations
                (guest_id, room_id, check_in, check_out,
                 guest_count, total_cost)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (guest_id, room_id, check_in, check_out,
                 guest_count, total_cost)
            )
            return cursor.lastrowid

    def get_all_reservations(self):
        with get_connection() as conn:
            return conn.execute(
                """
                SELECT Reservations.*, Guests.full_name, Rooms.room_number
                FROM Reservations
                JOIN Guests ON Reservations.guest_id = Guests.guest_id
                JOIN Rooms ON Reservations.room_id = Rooms.room_id
                ORDER BY reservation_id DESC
                """
            ).fetchall()

    def cancel_reservation(self, reservation_id):
        with get_connection() as conn:
            cursor = conn.execute(
                """
                UPDATE Reservations
                SET status = 'Cancelled'
                WHERE reservation_id = ? AND status = 'Confirmed'
                """,
                (reservation_id,)
            )
            return cursor.rowcount > 0

    # ---------- Admin ----------

    def add_admin(self, username, password):
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO Admins (username, password) VALUES (?, ?)",
                (username, password)
            )
            return cursor.lastrowid

    def get_admin(self, username):
        with get_connection() as conn:
            return conn.execute(
                "SELECT * FROM Admins WHERE username = ?", (username,)
            ).fetchone()
