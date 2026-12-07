import pytest
from contact_engine.normalizer import PhoneNormalizer


@pytest.mark.parametrize("raw", [
    "03001234567", "0300-1234567", "+92 300 1234567",
    "923001234567", "(0300) 123 4567", "0092 300 1234567",
])
def test_all_formats_normalize_to_same_number(raw):
    assert PhoneNormalizer.normalize(raw) == "+923001234567"


@pytest.mark.parametrize("raw", ["", "   ", "abc", "0300-12AB567", "12345", "030012345678901"])
def test_invalid_numbers_raise(raw):
    with pytest.raises(ValueError):
        PhoneNormalizer.normalize(raw)