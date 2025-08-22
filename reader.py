# Napisz program, który odczyta wejściowy plik CSV, następnie zmodyfikuje go i wyświetli w terminalu jego zawartość, a na końcu zapisze w wybranej lokalizacji.
# Uruchomienie programu przez terminal:
#
# python reader.py <plik_wejsciowy> <plik_wyjsciowy> <zmiana_1> <zmiana_2> ... <zmiana_n>
#
# - <plik_wejsciowy> - nazwa pliku, który ma zostać odczytany, np. in.csv
# - <plik_wyjsciowy> - nazwa pliku, do którego ma zostać zapisana zawartość, np. out.csv
# - <zmiana_x> - Zmiana w postaci "x,y,wartosc" - x (kolumna) oraz y (wiersz) są współrzędnymi liczonymi od 0, natomiast "wartosc" zmianą która ma trafić na podane miejsce.
#
# Przykładowy plik wejściowy znajduje się w repozytorium pod nazwą "in.csv".

import sys

from utils import sprawdz_argumenty, wczytaj_plik_wejsciowy, wyswietl_dane, modyfikuj_dane, zapisz_dane, sprawdz_indexy

# sprawdzam czy użytkownik wpisał odpowidnią liczbę argumentów i czy plik wejściowy istnieje
if sprawdz_argumenty(sys.argv):

    argumenty = sys.argv
    sciezka_in = argumenty[1]
    sciezka_out = argumenty[2]

    # wczytuję zawartość wskazanego pliku
    dane = wczytaj_plik_wejsciowy(sciezka_in)

    # sprawdzam czy użytkownik wpisał prawidłowe numery kolumn i wierszy
    if sprawdz_indexy(argumenty, dane):

        # wyswietlam zawartość wskazanego pliku przed zmianą danych
        print(f"\nDane z pliku '{sciezka_in}' (przed modyfikacją):")
        wyswietl_dane(dane)

        # wprowadzam zmianę w danych
        nowe_dane = modyfikuj_dane(argumenty, dane)

        # wystwietlam dane po wprowadzonych zmianach
        print(f"\nDane po modyfikacji:")
        wyswietl_dane(nowe_dane)

        # zapisuję dane do wskazanego pliku out
        zapisz_dane(sciezka_out, nowe_dane)