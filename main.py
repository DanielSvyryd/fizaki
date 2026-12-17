import fiszki_modul 


def pokaz_menu(ile_slow):
    print()
    fiszki_modul.naglowek("FISZKI")
    print(f"  Słów w słowniku: {ile_slow}\n")
    print("  1  Dodaj słowo")
    print("  2  Pokaż wszystkie słowa")
    print("  3  Test")
    print("  4  Zapisz do pliku")
    print("  5  Wczytaj z pliku")
    print("  0  Wyjście\n")


def main():
    fiszki = {}  

    while True:                                  
        pokaz_menu(len(fiszki))
        wybor = input("Wybierz opcję: ").strip()
        print()

        if wybor == "1":
            fiszki_modul.dodaj_fiszke(fiszki)
        elif wybor == "2":
            fiszki_modul.pokaz_fiszki(fiszki)
        elif wybor == "3":
            fiszki_modul.test(fiszki)
        elif wybor == "4":
            fiszki_modul.zapisz(fiszki)
        elif wybor == "5":
            wczytane = fiszki_modul.wczytaj()
            if wczytane is not None:              
                fiszki = wczytane
        elif wybor == "0":
            fiszki_modul.sukces("Do widzenia!")
            break                                 
        else:
            fiszki_modul.blad("Nie ma takiej opcji, spróbuj jeszcze raz.")


if __name__ == "__main__":
    main()
