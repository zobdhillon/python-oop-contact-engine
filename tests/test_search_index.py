from contact_engine.models import Contact
from contact_engine.search_index import SearchIndex


def make_index():
    index = SearchIndex()
    ali = Contact(name="Ali Khan", phone="+923001234567", email="ali@mail.com")
    alina = Contact(name="Alina Shah", phone="+923211112223")
    sara = Contact(name="Sara Ali", phone="+923331234567")
    for c in (ali, alina, sara):
        index.add(c)
    return index, ali, alina, sara


def test_prefix_search_matches_multiple():
    index, ali, alina, sara = make_index()
    assert index.search("ali") == {ali.contact_id, alina.contact_id, sara.contact_id}


def test_search_is_case_insensitive():
    index, ali, *_ = make_index()
    assert ali.contact_id in index.search("KHAN")


def test_no_match_returns_empty():
    index, *_ = make_index()
    assert index.search("zzz") == set()


def test_empty_query_returns_empty():
    index, *_ = make_index()
    assert index.search("   ") == set()


def test_removed_contact_not_found():
    index, ali, *_ = make_index()
    index.remove(ali)
    assert ali.contact_id not in index.search("khan")