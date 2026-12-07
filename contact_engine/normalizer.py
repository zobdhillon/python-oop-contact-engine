import re

class PhoneNormalizer:
    """Converts Pakistani phone numbers to one standard format: +92XXXXXXXXXX"""

    @staticmethod
    def normalize(raw: str) -> str:
        if not raw or not raw.strip():
            raise ValueError("Phone number cannot be empty")
        if re.search(r"[A-Za-z]", raw):
            raise ValueError("Phone number cannot contain letters")

        digits = re.sub(r"\D", "", raw)  

        if digits.startswith("0092"):
            digits = digits[4:]
        elif digits.startswith("92"):
            digits = digits[2:]
        elif digits.startswith("0"):
            digits = digits[1:]

        if len(digits) != 10:
            raise ValueError(f"Invalid phone number: {raw}")
        return "+92" + digits