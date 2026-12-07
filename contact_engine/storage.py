import csv
from pathlib import Path

from contact_engine.models import Contact

FIELDS = ["contact_id", "name", "phone", "email"]


class CSVStorage:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load(self) -> list:
        if not self.file_path.exists():
            return []
        with open(self.file_path, newline="", encoding="utf-8") as f:
            return [Contact.from_dict(row) for row in csv.DictReader(f)]

    def save(self, contacts) -> None:
        with open(self.file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            for contact in contacts:
                writer.writerow(contact.to_dict())