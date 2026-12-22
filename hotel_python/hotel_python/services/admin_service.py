import hashlib
import secrets
import hmac


class AdminService:

    def __init__(self, repository=None):
        if repository is None:
            from repositories.hotel_repository import HotelRepository
            repository = HotelRepository()
        self.repository = repository

    def _hash_password(self, password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)

        hashed = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200000
        ).hex()

        return f"{salt}${hashed}"

    def create_admin(self, username, password):
        if not username or not password:
            raise ValueError("Username and password are required.")

        if self.repository.get_admin(username):
            raise ValueError("Username already exists.")

        self.repository.add_admin(
            username,
            self._hash_password(password)
        )
        return True

    def login(self, username, password):
        if not username or not password:
            return False

        admin = self.repository.get_admin(username)

        if not admin:
            return False

        stored_password = admin["password"]

        if "$" not in stored_password:
            if hmac.compare_digest(stored_password, password):
                from database.connection import get_connection

                with get_connection() as connection:
                    connection.execute(
                        "UPDATE Admins SET password = ? WHERE username = ?",
                        (self._hash_password(password), username)
                    )

                return True

            return False

        salt = stored_password.split("$", 1)[0]
        new_hash = self._hash_password(password, salt)

        return hmac.compare_digest(stored_password, new_hash)

    def add_room(self, room_number, room_type, capacity, price):
        if capacity <= 0 or price <= 0:
            raise ValueError("Capacity and price must be positive.")

        return self.repository.add_room(
            room_number, room_type, capacity, price
        )
