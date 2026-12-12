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

