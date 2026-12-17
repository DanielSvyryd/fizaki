import random   
import json     

NAZWA_PLIKU = "fiszki.json"   


# ---------- Wygląd ----------

def naglowek(tekst):
    """Wyświetla nagłówek w ramce."""
    szerokosc = 34
    print("╔" + "═" * szerokosc + "╗")
    print("║" + tekst.center(szerokosc) + "║")
    print("╚" + "═" * szerokosc + "╝")


def sukces(tekst):
    print("✔ " + tekst)


def blad(tekst):
    print("✘ " + tekst)


def pasek_postepu(poprawne, wszystkie):
    """Rysuje pasek wyniku, np. [██████░░░░] 60%."""
    dlugosc = 20
    wypelnione = round(poprawne / wszystkie * dlugosc)
    procent = round(poprawne / wszystkie * 100)
    return "[" + "█" * wypelnione + "░" * (dlugosc - wypelnione) + f"] {procent}%"


# ---------- Logika ----------

def dodaj_fiszke(fiszki):
    """Dodaje nowe słowo i jego tłumaczenie do słownika fiszki."""
    naglowek("DODAJ SŁOWO")
    slowo = input("Słowo po angielsku: ").strip().lower()
    tlumaczenie = input("Tłumaczenie po polsku: ").strip().lower()

    if slowo == "" or tlumaczenie == "":
        blad("Oba pola muszą być wypełnione.")
        return

    fiszki[slowo] = tlumaczenie         
    sukces(f"Dodano: {slowo} — {tlumaczenie}")


def pokaz_fiszki(fiszki):
    """Wyświetla wszystkie fiszki w kolejności alfabetycznej."""
    naglowek("MOJE SŁOWA")
    if len(fiszki) == 0:
        blad("Słownik jest pusty.")
        return

    print(f"Liczba fiszek: {len(fiszki)}\n")
    for slowo in sorted(fiszki):       
        print(f"  {slowo:<15} → {fiszki[slowo]}")


def test(fiszki):
    """Test: program pyta o losowe słowa, użytkownik wpisuje tłumaczenie."""
    naglowek("TEST")

    if len(fiszki) == 0:                        
        blad("Słownik jest pusty, najpierw dodaj słowa.")
        return

    try:
        ile = int(input(f"Ile pytań? (1–{len(fiszki)}): "))   
    except ValueError:
        blad("Musisz wpisać liczbę całkowitą.")
        return

    if ile < 1 or ile > len(fiszki):              
        blad(f"Wpisz liczbę od 1 do {len(fiszki)}.")
        return

    slowa = random.sample(list(fiszki), ile)      
    poprawne = 0

    for i in range(ile):
        slowo = slowa[i]                           
        print(f"\n{i + 1}/{ile}  Przetłumacz słowo: {slowo}")
        odpowiedz = input("> ").strip().lower()

        if odpowiedz == fiszki[slowo]:
            sukces("Dobrze")
            poprawne += 1
        else:
            blad(f"Źle. Poprawna odpowiedź: {fiszki[slowo]}")

    print(f"\nWynik: {poprawne} / {ile}")
    print(pasek_postepu(poprawne, ile))


def zapisz(fiszki):
    """Zapisuje słownik do pliku fiszki.json."""
    try:
        with open(NAZWA_PLIKU, "w", encoding="utf-8") as plik:
            json.dump(fiszki, plik, ensure_ascii=False, indent=2)
        sukces(f"Zapisano fiszki ({len(fiszki)}) do pliku {NAZWA_PLIKU}.")
    except OSError:
        blad("Nie udało się zapisać pliku.")


def wczytaj():
    """Wczytuje słownik z pliku. Zwraca słownik albo None, jeśli się nie udało."""
    try:
        with open(NAZWA_PLIKU, "r", encoding="utf-8") as plik:
            fiszki = json.load(plik)
        sukces(f"Wczytano fiszki ({len(fiszki)}) z pliku {NAZWA_PLIKU}.")
        return fiszki
    except FileNotFoundError:
        blad("Plik jeszcze nie istnieje. Najpierw zapisz fiszki.")
    except json.JSONDecodeError:
        blad("Plik jest uszkodzony.")
    return None

