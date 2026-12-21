
class ExpenseManager:
    def __init__(self, limit=50000):
        self.limit = limit

    def havi_osszesites(self, expenses, honap, ev):
        return havi_osszesites(expenses, honap, ev)

    def keret_ellenorzes(self, osszeg):
        return osszeg > self.limit


def havi_osszesites(expenses, honap, ev):
    havi = [
        e for e in expenses
        if e.date.month == honap and e.date.year == ev
    ]

    osszeg = sum(e.amount for e in havi)

    return {
        "osszeg": osszeg,
        "darab": len(havi),
        "figyelmeztetes": osszeg > 50000
    }
