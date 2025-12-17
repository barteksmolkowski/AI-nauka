from PIL import Image
import random

class MacierzRGB:
    def __init__(self, dane):
        self.dane = dane
        self.wys = len(self.dane)
        self.szer = len(self.dane[0])

    @classmethod
    def from_png(cls, sciezka):
        img = Image.open(sciezka).convert("RGB")
        szer, wys = img.size

        macierz = []
        for y in range(wys):
            wiersz = []
            for x in range(szer):
                wiersz.append(img.getpixel((x, y)))
            macierz.append(wiersz)

        return cls(macierz)

    @classmethod
    def generate_random_matrix_of_tuples(cls, x, y, dlugosc_krotki, od, do, ilosc):
        macierze = []
        for _ in range(ilosc):
            macierz = []
            for _ in range(x):
                linia = []
                for _ in range(y):
                    if dlugosc_krotki >= 1:
                        linia.append([random.randint(od, do) for _ in range(dlugosc_krotki)])
                    else:
                        linia.append(random.randint(od, do))
                macierz.append(linia)
            macierze.append(macierz)
        
        if len(macierze) == 1:
            return cls(macierze[0])
        else:
            return cls(macierze)

    @staticmethod
    def dot_product(macierz1, macierz2):
        wynik = []
        for i in range(len(macierz1)):
            wiersz = []
            for j in range(len(macierz1[0])):
                el1 = macierz1[i][j]
                el2 = macierz2[i][j]
                if isinstance(el1, (list, tuple)) and isinstance(el2, (list, tuple)):
                    nowy_element = tuple(a*b for a, b in zip(el1, el2))
                else:
                    nowy_element = el1 * el2
                wiersz.append(nowy_element)
            wynik.append(wiersz)
        return wynik

    @staticmethod
    def matrix_multiplication(A, B):
        wynik = []
        for i in range(len(A)):
            wiersz = []
            for j in range(len(B[0])):
                suma = 0
                for k in range(len(B)):
                    suma += A[i][k] * B[k][j]
                wiersz.append(suma)
            wynik.append(wiersz)
        return wynik

    @staticmethod
    def show_matrices(lista, ilosc):
        for macierz in lista:
            for i, rzad in enumerate(macierz):
                print(rzad)
                if i == ilosc:
                    break
            print("\n")
