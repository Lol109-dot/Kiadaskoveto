from datetime import date
from types import SimpleNamespace

from services.expense_service import havi_osszesites


def test_havi_osszesites():
    adatok = [
        SimpleNamespace(amount=30000, date=date(2026, 12, 5)),
        SimpleNamespace(amount=25000, date=date(2026, 12, 10)),
        SimpleNamespace(amount=10000, date=date(2026, 11, 5))
    ]

    eredmeny = havi_osszesites(adatok, 12, 2026)

    assert eredmeny["osszeg"] == 55000
    assert eredmeny["darab"] == 2
    assert eredmeny["figyelmeztetes"] is True

def test_havi_keret_pontosan_50000():
    adatok = [
        SimpleNamespace(
            amount=30000,
            date=date(2026, 12, 5)
        ),
        SimpleNamespace(
            amount=20000,
            date=date(2026, 12, 10)
        )
    ]

    eredmeny = havi_osszesites(adatok, 12, 2026)

    assert eredmeny["osszeg"] == 50000
    assert eredmeny["figyelmeztetes"] is False

def test_havi_osszesites_ures_lista():
    eredmeny = havi_osszesites([], 12, 2026)

    assert eredmeny["osszeg"] == 0
    assert eredmeny["darab"] == 0
    assert eredmeny["figyelmeztetes"] is False
