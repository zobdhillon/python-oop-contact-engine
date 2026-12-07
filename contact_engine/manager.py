from contact_engine.models import Contact
from contact_engine.normalizer import PhoneNormalizer
from contact_engine.search_index import SearchIndex
from contact_engine.storage import CSVStorage


class DuplicateContactError(Exception):
    pass


class ContactNotFoundError(Exception):
    pass


class ContactManager:
    def __init__(self, storage: CSVStorage):
        self.storage = storage
        self.index = SearchIndex()
        self.contacts = {}
        for contact in self.storage.load():
            self.contacts[contact.contact_id] = contact
            self.index.add(contact)

    def _check_duplicate(self, phone, ignore_id=None):
        for c in self.contacts.values():
            if c.phone == phone and c.contact_id != ignore_id:
                raise DuplicateContactError(f"{phone} already belongs to {c.name}")

    def _save(self):
        self.storage.save(self.contacts.values())

    # CREATE
    def add(self, name, phone, email=""):
        phone = PhoneNormalizer.normalize(phone)
        self._check_duplicate(phone)
        contact = Contact(name=name, phone=phone, email=email)
        self.contacts[contact.contact_id] = contact
        self.index.add(contact)
        self._save()
        return contact

    # READ
    def get(self, contact_id):
        if contact_id not in self.contacts:
            raise ContactNotFoundError(f"No contact with id {contact_id}")
        return self.contacts[contact_id]

    def list_all(self):
        return sorted(self.contacts.values(), key=lambda c: c.name.lower())

    def search(self, query):
        ids = self.index.search(query)
        return sorted((self.contacts[i] for i in ids), key=lambda c: c.name.lower())

    # UPDATE
    def update(self, contact_id, name=None, phone=None, email=None):
        old = self.get(contact_id)
        new_phone = PhoneNormalizer.normalize(phone) if phone else old.phone
        self._check_duplicate(new_phone, ignore_id=contact_id)
        updated = Contact(
            name=name if name is not None else old.name,
            phone=new_phone,
            email=email if email is not None else old.email,
            contact_id=contact_id,
        )
        self.index.remove(old)
        self.contacts[contact_id] = updated
        self.index.add(updated)
        self._save()
        return updated

    # DELETE
    def delete(self, contact_id):
        contact = self.get(contact_id)
        self.index.remove(contact)
        del self.contacts[contact_id]
        self._save()