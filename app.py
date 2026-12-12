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

# Efekt padającego śniegu dla klimatu świątecznego
st.snow()

# Świąteczna stylizacja CSS (tło, kolory świątecznej zieleni i czerwieni, stylizacja paragonu)
st.markdown("""
    <style>
    .stApp {
        background-image: url('https://images.unsplash.com/photo-1544816155-12df9643f363?q=80&w=1920&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    .main-container {
        background-color: rgba(255, 255, 255, 0.93);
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

# Umieszczenie elementów w stylizowanym kontenerze
st.markdown('<div class="main-container">', unsafe_allow_html=True)

st.title("🎄 Świąteczny Magazyn Spożywczy ❄️")
st.write("Etap 1: Praca w pamięci aplikacji (struktura dwuplikowa z grafikami oraz paragonami).")

# Inicjalizacja danych w st.session_state (wykonywana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)
if "paragony" not in st.session_state:
    st.session_state["paragony"] = []

# Formularz operacji magazynowych
st.subheader("📥/📤 Panel Operacji")

with st.form("formularz_operacji"):
    typ_operacji = st.selectbox(
        "Wybierz rodzaj operacji:",
        options=["Przyjęcie zewnętrzne (PZ)", "Wydanie zewnętrzne / Sprzedaż (WZ)"]
    )
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Chleb, Mleko, Ser żółty").strip()
    ilosc_towaru = st.number_input("Ilość (sztuki):", min_value=1, value=1, step=1)
    
    zatwierdz = st.form_submit_button("Zatwierdź i wykonaj")

# Obsługa formularza po kliknięciu
if zatwierdz:
    if not nazwa_towaru:
        st.error("Proszę podać nazwę towaru!")
    else:
        try:
            if typ_operacji == "Przyjęcie zewnętrzne (PZ)":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc_towaru
                )
                st.success(f"Pomyślnie przyjęto {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
            else:
                # Wydanie towaru z rejestracją paragonu
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    nazwa_towaru,
                    ilosc_towaru
                )
                st.success(f"Pomyślnie wydano {ilosc_towaru} szt. towaru '{nazwa_towaru}'.")
                
                # Generowanie paragonu fiskalnego
                cena_jednostkowa = round(random.uniform(2.5, 12.0), 2)
                razem = round(cena_jednostkowa * ilosc_towaru, 2)
                nowy_paragon = {
                    "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "towar": nazwa_towaru,
                    "ilosc": ilosc_towaru,
                    "cena_jedn": cena_jednostkowa,
                    "razem": razem
                }
                st.session_state["paragony"].append(nowy_paragon)
        except ValueError as e:
            # Wyświetlamy błąd zgłoszony z logiki biznesowej
            st.error(str(e))

# Wyświetlanie tabeli z towarami i ich świątecznymi ikonami
st.subheader("📦 Aktualny stan magazynu")
df_kopia = st.session_state["towary"].copy()
df_kopia["grafika"] = df_kopia["nazwa"].apply(magazyn.pobierz_ikone)

# Uporządkowanie kolumn
df_do_pokazania = df_kopia[["grafika", "nazwa", "liczba"]]
st.dataframe(df_do_pokazania, use_container_width=True, hide_index=True)

# Wyświetlanie wygenerowanego paragonu (jeśli istnieje)
if st.session_state["paragony"]:
    st.subheader("🧾 Ostatni wygenerowany paragon")
    ostatni = st.session_state["paragony"][-1]
    
    paragon_szablon = f"""
    <div class="receipt-box">
        <p style='text-align: center; margin: 0; font-weight: bold;'>🎄 DELIKATESY ŚWIĄTECZNE 🎄</p>
        <p style='text-align: center; margin: 0; font-size: 11px;'>--- PARAGON FISKALNY ---</p>
        <p style='font-size: 12px; margin: 10px 0;'>Data: {ostatni['data']}</p>
        <hr style='border-top: 1px dashed #333; margin: 5px 0;'>
        <p style='margin: 5px 0;'>{magazyn.pobierz_ikone(ostatni['towar'])} {ostatni['towar']}</p>
        <p style='margin: 5px 0; text-align: right;'>{ostatni['ilosc']} szt. x {ostatni['cena_jedn']:.2f} zł = <b>{ostatni['razem']:.2f} zł</b></p>
        <hr style='border-top: 1px dashed #333; margin: 5px 0;'>
        <p style='font-size: 16px; font-weight: bold; text-align: right; margin: 0;'>SUMA: {ostatni['razem']:.2f} zł</p>
        <p style='text-align: center; font-size: 10px; margin-top: 10px; color: #555;'>Wesołych Świąt oraz smacznego!</p>
    </div>
    """
    st.markdown(paragon_szablon, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)
