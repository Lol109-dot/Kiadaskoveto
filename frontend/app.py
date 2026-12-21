import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

import streamlit as st
import requests
import pandas as pd

from types import SimpleNamespace
from services.expense_service import ExpenseManager



API = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)



st.set_page_config(
    page_title="Kiadáskövető",
    page_icon="💸",
    layout="wide"
)

st.title("💸 Kiadáskövető")
st.write("Kövesd nyomon, mire megy el a pénzed!")



st.subheader("Új kiadás")

with st.form("expense_form"):
    title = st.text_input("Mit vásároltál?")

    amount = st.number_input(
        "Összeg (Ft)",
        min_value=1
    )

    category = st.selectbox(
        "Kategória",
        ["Etel", "Utazas", "Szórakozás", "Vásárlás", "Egyéb"]
    )

    date = st.date_input("Dátum")

    submit = st.form_submit_button("Kiadás mentése")

    if submit:
        if not title.strip():
            st.error("Add meg, mit vásároltál!")
        else:
            data = {
                "title": title,
                "amount": amount,
                "category": category,
                "date": str(date)
            }

            try:
                r = requests.post(
                    f"{API}/expenses",
                    json=data,
                    timeout=10
                )

                if r.status_code in (200, 201):
                    st.success("Kiadás sikeresen elmentve!")
                    st.rerun()
                else:
                    st.error(f"Hiba: {r.text}")

            except requests.RequestException:
                st.error("Nem sikerült kapcsolódni a szerverhez.")


st.divider()



st.subheader("Összes kiadás")

try:
    r = requests.get(
        f"{API}/expenses",
        timeout=10
    )

    r.raise_for_status()
    expenses = r.json()

    if expenses:
        df = pd.DataFrame(expenses)


        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Összes költés",
                f"{df['amount'].sum():,.0f} Ft"
            )

        with col2:
            st.metric(
                "Kiadások száma",
                len(df)
            )


        st.subheader("Kiadások szűrése")

        cats = ["Összes"] + sorted(
            df["category"].unique().tolist()
        )

        selected = st.selectbox(
            "Kategória",
            cats
        )

        filtered = (
            df if selected == "Összes"
            else df[df["category"] == selected]
        )

        st.dataframe(
            filtered,
            use_container_width=True
        )


        adatok = [
            SimpleNamespace(
                amount=row["amount"],
                date=pd.to_datetime(row["date"]).date()
            )
            for row in expenses
        ]

        most = pd.Timestamp.now()

        manager = ExpenseManager(limit=50000)

        eredmeny = manager.havi_osszesites(
            adatok,
            most.month,
            most.year
        )

        st.subheader("Havi költési figyelmeztetés")

        st.metric(
            "Ebben a hónapban",
            f"{eredmeny['osszeg']:,.0f} Ft"
        )

        if eredmeny["figyelmeztetes"]:
            st.warning(
                "Átlépted az 50 000 Ft-os havi költési keretet!"
            )
        else:
            st.success(
                "Még nem lépted át az 50 000 Ft-os keretet."
            )


        st.subheader("Költések kategóriánként")

        chart = df.groupby("category")["amount"].sum()

        st.bar_chart(chart)

    else:
        st.info("Még nincs rögzített kiadás.")

except requests.RequestException:
    st.error(
        "Nem elérhető a backend. "
        "Ellenőrizd az API-kapcsolatot!"
    )
except (KeyError, ValueError) as e:
    st.error(f"Adatfeldolgozási hiba: {e}")


