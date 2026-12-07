from contact_engine.models import Contact
from contact_engine.storage import CSVStorage


def test_load_missing_file_returns_empty(tmp_path):
    assert CSVStorage(tmp_path / "none.csv").load() == []


def test_save_then_load_roundtrip(tmp_path):
    storage = CSVStorage(tmp_path / "contacts.csv")
    contacts = [
        Contact(name="Ali", phone="+923001234567"),
        Contact(name="Sara", phone="+923211112223", email="s@m.com"),
    ]
    storage.save(contacts)
    assert storage.load() == contacts


def test_save_empty_list(tmp_path):
    storage = CSVStorage(tmp_path / "contacts.csv")
    storage.save([])
    assert storage.load() == []