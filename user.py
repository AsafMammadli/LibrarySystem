class Member:
    def __init__(self, member_id, name, phone, email, borrowed_books=None):
        self.member_id = str(member_id)
        self.name = name
        self.phone = phone
        self.email = email
        self.borrowed_books = borrowed_books if borrowed_books is not None else []

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "borrowed_books": self.borrowed_books
        }

    @staticmethod
    def from_dict(data):
        return Member(
            member_id=data["member_id"],
            name=data["name"],
            phone=data["phone"],
            email=data["email"],
            borrowed_books=data.get("borrowed_books", [])
        )