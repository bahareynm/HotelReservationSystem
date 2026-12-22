class Reservation:
    def __init__(self, guest_id, room_id, check_in, check_out,
                 guest_count, total_cost, status="Confirmed",
                 reservation_id=None):
        self.reservation_id = reservation_id
        self.guest_id = guest_id
        self.room_id = room_id
        self.check_in = check_in
        self.check_out = check_out
        self.guest_count = guest_count
        self.total_cost = total_cost
        self.status = status
