import pandas as pd
import random

def generuj_towary(seed=42):
    """Generuje początkową listę 7 przykładowych towarów spożywczych z losowymi ilościami."""
    rng = random.Random(seed)
    artykuly = ["Chleb", "Mleko", "Masło", "Jaja (10szt)", "Ser gouda", "Mąka pszenna", "Cukier"]
    
    dane = []
    for towar in artykuly:
        ilosc = rng.randint(10, 50)
        dane.append({"nazwa": towar, "liczba": ilosc})
        
    # Tworzymy DataFrame o wymaganych kolumnach
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    """Przyjmuje towar do magazynu. Zwraca nowy DataFrame."""
    # Pracujemy na kopii DataFrame
    nowy_df = df.copy()
    n = int(n)
    nazwa_szukana = nazwa.strip()
    
    # Sprawdzamy czy towar już istnieje w tabeli (ignorując wielkość liter)
    maska = nowy_df["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if maska.any():
        # Zwiększamy liczbę istniejącego towaru
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, "liczba"] += n
    else:
        # Dodajemy nowy wiersz za pomocą pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_szukana, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    """Wydaje towar z magazynu. Zgłasza ValueError w przypadku braku lub niedoboru."""
    nowy_df = df.copy()
    n = int(n)
    nazwa_szukana = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if not maska.any():
        raise ValueError(f"Towar '{nazwa_szukana}' nie istnieje w magazynie!")
        
    indeks = nowy_df[maska].index[0]
    aktualny_stan = nowy_df.loc[indeks, "liczba"]
    
    if aktualny_stan < n:
        raise ValueError(f"Brak wystarczającej ilości towaru '{nazwa_szukana}' na stanie! Dostępne: {aktualny_stan}, żądane: {n}")
        
    # Zmniejszamy stan towaru (przy stanie 0 towar zostaje w tabeli)
    nowy_df.loc[indeks, "liczba"] -= n
    return nowy_df
    import pandas as pd
import random
import pandas as pd
import random

# Słownik przypisujący świąteczne ikony emoji do towarów spożywczych
IKONY_TOWAROW = {
    "chleb": "🍞",
    "mleko": "🥛",
    "masło": "🧈",
    "jaja (10szt)": "🥚",
    "ser gouda": "🧀",
    "mąka pszenna": "🌾",
    "cukier": "🍬",
    "default": "📦"
}

def pobierz_ikone(nazwa):
    """Zwraca odpowiednią ikonę emoji dla danej nazwy towaru."""
    return IKONY_TOWAROW.get(nazwa.lower().strip(), IKONY_TOWAROW["default"])

def generuj_towary(seed=42):
    """Generuje początkową listę 7 przykładowych towarów spożywczych z losowymi ilościami."""
    rng = random.Random(seed)
    artykuly = ["Chleb", "Mleko", "Masło", "Jaja (10szt)", "Ser gouda", "Mąka pszenna", "Cukier"]
    
    dane = []
    for towar in artykuly:
        ilosc = rng.randint(10, 50)
        dane.append({"nazwa": towar, "liczba": ilosc})
        
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    """Przyjmuje towar do magazynu. Zwraca nowy DataFrame."""
    nowy_df = df.copy()
    n = int(n)
    nazwa_szukana = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if maska.any():
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, "liczba"] += n
    else:
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa_szukana, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    """Wydaje towar z magazynu. Zgłasza ValueError przy braku lub niedoborze."""
    nowy_df = df.copy()
    n = int(n)
    nazwa_szukana = nazwa.strip()
    
    maska = nowy_df["nazwa"].str.lower() == nazwa_szukana.lower()
    
    if not maska.any():
        raise ValueError(f"Towar '{nazwa_szukana}' nie istnieje w magazynie!")
        
    indeks = nowy_df[maska].index[0]
    aktualny_stan = nowy_df.loc[indeks, "liczba"]
    
    if aktualny_stan < n:
        raise ValueError(f"Brak wystarczającej ilości towaru '{nazwa_szukana}'! Dostępne: {aktualny_stan}, żądane: {n}")
        
    nowy_df.loc[indeks, "liczba"] -= n
    return nowy_df


    
