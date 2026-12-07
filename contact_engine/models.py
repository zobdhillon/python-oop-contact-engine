from dataclasses import dataclass, field
import uuid


@dataclass
class Contact:
    name: str
    phone: str
    email: str = ""
    contact_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8])

    def __post_init__(self):
        self.name = self.name.strip()
        self.email = self.email.strip().lower()
        if not self.name:
            raise ValueError("Name cannot be empty")

    def to_dict(self) -> dict:
        return {
            "contact_id": self.contact_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Contact":
        return cls(
            name=data["name"],
            phone=data["phone"],
            email=data.get("email", ""),
            contact_id=data["contact_id"],
        )