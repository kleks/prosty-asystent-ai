import pytest
from app import wygeneruj_podsumowanie

def test_za_krotki_tekst():
    with pytest.raises(ValueError, match="za krótki"):
        wygeneruj_podsumowanie("Hej", "falszywy-klucz")

def test_pusty_tekst():
    with pytest.raises(ValueError):
        wygeneruj_podsumowanie("   ", "falszywy-klucz")
