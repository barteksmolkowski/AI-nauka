# #
# Zadanie. 
# numpy. MUL (multiplication, mnożenie)
# 1. Wczytaj obrazek o rozmiarze np. 32 x 32, 128x128 (wziąć zdjęcje z internetu 32 x 32). 
# 2. Dany obrazek chcesz przechować w macierzy N x M (gdzie N i M to jest wielkość), numpy - 2d  array, [][]
# 3. Wygenerować maceirze o takim samej wielkosći o nazwie "weight", a nastepnie
# 4. Następnie wykonać operacje mnożnia macierzy input x weight = output.
# 5** Zastanowić się jak napisać szybki algorytm mnożenia macierzy:) -> from scratch!(odręcznie)
# *** użyj  numpy, oraz ** napisz samodzielnei algorytm mnożenia O(n ^ 2) -> O(....)
from PIL import Image
import random

def pobierz_i_przekonwertuj_na_macierz_png(sciezka):
    img = Image.open(sciezka)
    img = img.convert("RGB")

    szer, wys = img.size

    macierz = []
    for y in range(wys):
        wiersz = []
        for x in range(szer):
            wiersz.append(img.getpixel((x, y)))
        macierz.append(wiersz)

np_obraz = [[(1, 4, 6), (1, 4, 6), (1, 4, 6)],
            [(1, 4, 6), (1, 4, 6), (1, 4, 6)],
            [(1, 4, 6), (1, 4, 6), (1, 4, 6)]]

def wygeneruj_losowa_macierz_krotek(x, y, dlugosc_krotki):
    macierz = []
    for i in range(x):
        linia = []
        for j in range(y):
            if dlugosc_krotki >= 1:
                
                0 # dodaj tyle losowych do krotki
            else:
                0 # jedna
        macierz.append(linia)

sciezka = "C:/Users/barte/OneDrive/Pictures/zdjecie_32.png"

macierz = pobierz_i_przekonwertuj_na_macierz_png(sciezka)

szerokosc = len(macierz[0])
wysokosc = len(macierz)

print(f"Obraz szerokość (x): {szerokosc}, wysokość (y): {wysokosc}")



