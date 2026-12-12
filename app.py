import streamlit as st
import pandas as pd
import magazyn

# Ustawienia strony Streamlit
st.set_page_config(page_title="Magazyn Spożywczy", layout="centered")
st.title("🏪 System Zarządzania Magazynem Spożywczym")
st.write("Etap 1: Praca w pamięci aplikacji (bez zapisu do pliku/bazy danych).")

# Inicjalizacja danych w st.session_state (wykonywana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji Magazynowych")

with st.form("formularz_operacji"):
    typ_operacji = st.selectbox(
        "Wybierz rodzaj operacji:",
        options=["Przyjęcie zewnętrze (PZ)", "Wydanie zewnętrzne (WZ)"]
    )
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Chleb, Ser żółty").strip()
    ilosc_towaru = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    zatwierdz = st.form_submit_button("Zatwierdź i wykonaj")

# Obsługa formularza po kliknięciu
if zatwierdz:
    if not nazwa_towaru:
        st.error("Proszę podać nazwę towaru!")
    else:
        try:
            if typ_operacji == "Przyjęcie zewnętrze (PZ)":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc_towaru
                )
                st.success(f"Pomyślnie przyjęto {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
            else:
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], 
                    nazwa_towaru, 
                    ilosc_towaru
                )
                st.success(f"Pomyślnie wydano {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
        except ValueError as e:
            # Wyświetlamy błąd zgłoszony z logiki biznesowej
            st.error(str(e))

# Wyświetlanie aktualnego stanu magazynowego
st.subheader("📦 Aktualny stan magazynu")
df_wyswietlany = st.session_state["towary"]
st.dataframe(df_wyswietlany, use_container_width=True)
import streamlit as st
import pandas as pd
import random
import magazyn
from datetime import datetime

# Ustawienia strony Streamlit
st.set_page_config(page_title="Świąteczny Magazyn Spożywczy", layout="centered", page_icon="🎄")

# Efekt padającego śniegu
st.snow()

# Świąteczna stylizacja CSS
st.markdown("""
    <style>
    .stApp {
        background-image: url('https://images.unsplash.com/photo-1544816155-12df9643f363?q=80&w=1920&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .main-container {
        background-color: rgba(255, 255, 255, 0.95);
        padding: 30px;
        border-radius: 15px;
        border: 3px solid #b3000c;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-bottom: 25px;
    }
    h1, h2, h3 {
        color: #1e4620 !important;
        font-family: 'Georgia', serif;
    }
    .stButton>button {
        background-color: #b3000c !important;
        color: white !important;
        font-weight: bold;
        border-radius: 8px;
    }
    .receipt-box {
        background-color: #fcfbf7;
        border: 2px dashed #333;
        font-family: 'Courier New', Courier, monospace;
        padding: 15px;
        border-radius: 6px;
        color: #111;
        margin-top: 15px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-container">', unsafe_allow_html=True)

st.title("🎄 Świąteczny Magazyn Spożywczy ❄️")
st.write("Zarządzaj zapasami i wystawiaj świąteczne paragony z niespodziankami!")

# Inicjalizacja danych w st.session_state
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)
if "paragony" not in st.session_state:
    st.session_state["paragony"] = []
if "historia" not in st.session_state:
    st.session_state["historia"] = []

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji")
with st.form("formularz_operacji"):
    typ_operacji = st.selectbox(
        "Wybierz rodzaj operacji:",
        options=["Przyjęcie zewnętrzne (PZ)", "Wydanie zewnętrzne / Sprzedaż (WZ)"]
    )
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Chleb, Mleko, Ser żółty").strip()
    ilosc_towaru = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    # Dodatkowa opcja: świąteczny rabat
    rabat = st.selectbox(
        "Wybierz świąteczny rabat (tylko dla sprzedaży WZ):",
        options=["Brak rabatu", "Świąteczny prezent (-10%)", "Gwiazdkowy szał (-20%)"]
    )
    
    zatwierdz = st.form_submit_button("Zatwierdź i wykonaj")

# Obsługa formularza
if zatwierdz:
    if not nazwa_towaru:
        st.error("Proszę podać nazwę towaru!")
    else:
        timestamp_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            if typ_operacji == "Przyjęcie zewnętrzne (PZ)":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc_towaru
                )
                st.success(f"Pomyślnie przyjęto {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
                st.session_state["historia"].append({
                    "Czas": timestamp_now,
                    "Operacja": "PZ (Przyjęcie)",
                    "Towar": nazwa_towaru,
                    "Ilość": ilosc_towaru,
                    "Uwagi": "Dodano do magazynu"
                })
            else:
                # Wydanie towaru
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc_towaru
                )
                st.success(f"Pomyślnie wydano {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
                
                # Ustalenie rabatu
                procent_rabatu = 0.0
                if rabat == "Świąteczny prezent (-10%)":
                    procent_rabatu = 0.10
                elif rabat == "Gwiazdkowy szał (-20%)":
                    procent_rabatu = 0.20
                
                # Generowanie paragonu z losową ceną
                cena_jednostkowa = round(random.uniform(2.5, 12.0), 2)
                brutto = round(cena_jednostkowa * ilosc_towaru, 2)
                wartosc_rabatu = round(brutto * procent_rabatu, 2)
                razem = round(brutto - wartosc_rabatu, 2)
                
                nowy_paragon = {
                    "data": timestamp_now,
                    "towar": nazwa_towaru,
                    "ilosc": ilosc_towaru,
                    "cena_jedn": cena_jednostkowa,
                    "brutto": brutto,
                    "rabat_procent": int(procent_rabatu * 100),
                    "rabat_wartosc": wartosc_rabatu,
                    "razem": razem
                }
                st.session_state["paragony"].append(nowy_paragon)
                
                st.session_state["historia"].append({
                    "Czas": timestamp_now,
                    "Operacja": "WZ (Wydanie)",
                    "Towar": nazwa_towaru,
                    "Ilość": ilosc_towaru,
                    "Uwagi": f"Sprzedaż z rabatem {int(procent_rabatu * 100)}%"
                })
        except ValueError as e:
            st.error(str(e))

# Wyświetlanie tabeli
st.subheader("📦 Aktualny stan magazynu")
df_kopia = st.session_state["towary"].copy()
df_kopia["grafika"] = df_kopia["nazwa"].apply(magazyn.pobierz_ikone)
df_do_pokazania = df_kopia[["grafika", "nazwa", "liczba"]]
st.dataframe(df_do_pokazania, use_container_width=True, hide_index=True)

# Wyświetlanie paragonu
if st.session_state["paragony"]:
    st.subheader("🧾 Ostatni wygenerowany paragon")
    ostatni = st.session_state["paragony"][-1]
    
    linijka_rabatu = f"<p style='margin: 3px 0; color: #b3000c;'>Rabat ({ostatni['rabat_procent']}%): -{ostatni['rabat_wartosc']:.2f} zł</p>" if ostatni['rabat_procent'] > 0 else ""
    
    paragon_szablon = f"""
    <div class="receipt-box">
        <p style='text-align: center; margin: 0; font-weight: bold;'>🎄 DELIKATESY ŚWIĄTECZNE 🎄</p>
        <p style='text-align: center; margin: 0; font-size: 11px;'>--- PARAGON FISKALNY ---</p>
        <p style='font-size: 12px; margin: 10px 0;'>Data: {ostatni['data']}</p>
        <hr style='border-top: 1px dashed #333; margin: 5px 0;'>
        <p style='margin: 5px 0;'>{magazyn.pobierz_ikone(ostatni['towar'])} {ostatni['towar']}</p>
        <p style='margin: 5px 0; text-align: right;'>{ostatni['ilosc']} szt. x {ostatni['cena_jedn']:.2f} zł = {ostatni['brutto']:.2f} zł</p>
        {linijka_rabatu}
        <hr style='border-top: 1px dashed #333; margin: 5px 0;'>
        <p style='font-size: 16px; font-weight: bold; text-align: right; margin: 0;'>SUMA: {ostatni['razem']:.2f} zł</p>
        <p style='text-align: center; font-size: 10px; margin-top: 10px; color: #555;'>Dziękujemy i życzymy Wesołych Świąt!</p>
    </div>
    """
    st.markdown(paragon_szablon, unsafe_allow_html=True)

# Zwijana sekcja historii operacji
if st.session_state["historia"]:
    with st.expander("📊 Zobacz historię wszystkich operacji (Logs)"):
        st.dataframe(pd.DataFrame(st.session_state["historia"]), use_container_width=True, hide_index=True)

st.markdown('</div>', unsafe_allow_html=True)

