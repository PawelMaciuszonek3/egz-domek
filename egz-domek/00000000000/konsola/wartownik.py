import random

ROZMIAR_TABLICY = 50


def wypelnij_tablice(rozmiar):
    return [random.randint(1, 100) for _ in range(rozmiar)]


# ******************************************************
# nazwa funkcji: szukaj_z_wartownikiem
# argumenty: tablica - lista liczb calkowitych do przeszukania
#            szukana - wartosc, ktorej szukamy
# typ zwracany: int, indeks pierwszego wystapienia lub -1 gdy brak
# informacje: przeszukiwanie liniowe z wartownikiem (szukana dopisana na koniec)
# autor: 00000000000
# ******************************************************
def szukaj_z_wartownikiem(tablica, szukana):
    n = len(tablica)
    tablica.append(szukana)  # wartownik
    i = 0
    while tablica[i] != szukana:
        i += 1
    tablica.pop()  # usuniecie wartownika
    if i == n:
        return -1
    return i


if __name__ == "__main__":
    tablica = wypelnij_tablice(ROZMIAR_TABLICY)
    szukana = int(input("Podaj liczbe do wyszukania (1-100): "))
    indeks = szukaj_z_wartownikiem(tablica, szukana)
    print("Zawartosc tablicy:")
    print(", ".join(str(liczba) for liczba in tablica))
    if indeks == -1:
        print(f"Liczby {szukana} nie ma w tablicy.")
    else:
        print(f"Liczba {szukana} znajduje sie pod indeksem {indeks}.")
