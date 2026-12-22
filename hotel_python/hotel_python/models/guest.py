class Guest:
    def __init__(self, full_name, phone, email=None, guest_id=None):
        self.guest_id = guest_id
        self.full_name = full_name
        self.phone = phone
        self.email = email
