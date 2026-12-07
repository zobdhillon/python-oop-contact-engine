import pytest
from contact_engine.models import Contact


def test_contact_stores_fields():
    c = Contact(name="Ali Khan", phone="+923001234567", email="ali@mail.com")
    assert c.name == "Ali Khan"
    assert c.phone == "+923001234567"
    assert c.email == "ali@mail.com"


def test_name_is_stripped():
    c = Contact(name="   Ali Khan  ", phone="+923001234567")
    assert c.name == "Ali Khan"


def test_email_is_lowercased():
    c = Contact(name="Sara", phone="+923001112223", email="SARA@Mail.COM")
    assert c.email == "sara@mail.com"


def test_empty_name_raises_error():
    with pytest.raises(ValueError):
        Contact(name="   ", phone="+923001234567")


def test_each_contact_gets_unique_id():
    a = Contact(name="A", phone="1")
    b = Contact(name="B", phone="2")
    assert a.contact_id != b.contact_id


def test_to_dict_and_from_dict_roundtrip():
    original = Contact(name="Sara", phone="+923001112223", email="sara@mail.com")
    rebuilt = Contact.from_dict(original.to_dict())
    assert rebuilt == original