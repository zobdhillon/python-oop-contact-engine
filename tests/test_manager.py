import pytest
from contact_engine.manager import ContactManager, DuplicateContactError, ContactNotFoundError
from contact_engine.storage import CSVStorage


@pytest.fixture
def manager(tmp_path):
    return ContactManager(CSVStorage(tmp_path / "contacts.csv"))


def test_add_normalizes_phone(manager):
    assert manager.add("Ali", "0300-1234567").phone == "+923001234567"


def test_duplicate_phone_rejected(manager):
    manager.add("Ali", "03001234567")
    with pytest.raises(DuplicateContactError):
        manager.add("Ali Again", "+92 300 1234567")


def test_get_and_list_sorted(manager):
    zara = manager.add("Zara", "03001111111")
    ahmed = manager.add("Ahmed", "03002222222")
    assert manager.get(zara.contact_id) == zara
    assert manager.list_all() == [ahmed, zara]


def test_update_changes_fields(manager):
    c = manager.add("Ali", "03001234567")
    updated = manager.update(c.contact_id, name="Ali Khan", email="ALI@mail.com")
    assert updated.name == "Ali Khan"
    assert updated.email == "ali@mail.com"
    assert updated.phone == "+923001234567"


def test_update_to_existing_phone_rejected(manager):
    manager.add("Ali", "03001234567")
    sara = manager.add("Sara", "03211112223")
    with pytest.raises(DuplicateContactError):
        manager.update(sara.contact_id, phone="0300-1234567")


def test_update_refreshes_search_index(manager):
    c = manager.add("Ali", "03001234567")
    manager.update(c.contact_id, name="Bilal")
    assert manager.search("ali") == []
    assert manager.search("bilal")[0].name == "Bilal"


def test_delete(manager):
    c = manager.add("Ali", "03001234567")
    manager.delete(c.contact_id)
    assert manager.list_all() == []
    assert manager.search("ali") == []


def test_missing_id_raises(manager):
    with pytest.raises(ContactNotFoundError):
        manager.get("nope")
    with pytest.raises(ContactNotFoundError):
        manager.delete("nope")
    with pytest.raises(ContactNotFoundError):
        manager.update("nope", name="X")


def test_invalid_inputs_rejected(manager):
    with pytest.raises(ValueError):
        manager.add("", "03001234567")
    with pytest.raises(ValueError):
        manager.add("Ali", "not a phone")
    assert manager.list_all() == []


def test_data_persists_between_runs(tmp_path):
    path = tmp_path / "contacts.csv"
    first = ContactManager(CSVStorage(path))
    c = first.add("Ali", "03001234567")
    second = ContactManager(CSVStorage(path))
    assert second.get(c.contact_id) == c
    assert second.search("ali") == [c]