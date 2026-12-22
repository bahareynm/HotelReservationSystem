class Room:
    def __init__(self, room_number, room_type, capacity, price_per_night, room_id=None):
        self.room_id = room_id
        self.room_number = room_number
        self.room_type = room_type
        self.capacity = capacity
        self.price_per_night = price_per_night
