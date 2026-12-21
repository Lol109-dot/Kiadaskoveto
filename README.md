💸 Kiadáskövető
A projektről

A Kiadáskövető egy Pythonban készült alkalmazás, amely segít nyomon követni a mindennapi kiadásokat.

A projekt célja egy egyszerű, könnyen használható pénzügyi nyilvántartó létrehozása.

Fő funkciók
Új kiadások rögzítése.
Kiadások listázása.
Kategóriák szerinti szűrés.
Havi költések összesítése.
50 000 Ft-os havi költési keret figyelése.s
Kategóriánkénti diagram.
Adatok tárolása SQLite adatbázisban.
Felhasznált technológiák
Python 3.12
FastAPI
Streamlit
SQLAlchemy
Pandas
SQLite
Pytest
Projekt felépítése
backend/ – API és adatbáziskezelés
frontend/ – Streamlit felület
services/ – Feldolgozási logika
maintenance/ – Karbantartó program
tests/ – Automatikus tesztek
Helyi indítás

A függőségek telepítése:

bash
python -m pip install -r requirements.txt


Backend indítása:

bash
uvicorn backend.main:app --reload


Frontend indítása:

bash
streamlit run frontend/app.py


Tesztek futtatása:

bash
python -m pytest

Készítő

Python beadandó – Eszterházy Károly Katolikus Egyetem.

AI-eszközök

A fejlesztés során ChatGPT segítséget használtam a tervezéshez, a kód elkészítéséhez és a hibakereséshez. A működést tesztekkel és helyi futtatással ellenőriztem.