# obrazek rozbić na 3 kanały czyli trzy obrazki jako 3 macierze będące odzielnym kanałem (bez krotek)
# zrobić mnożenie macierzy

# pomnożyć odzielnie wyniki dzielenia 3 kanałowego przez wybrany filtr
# jak się nie mieści poszerzyć o -1

# napisać w klasach
# zrobić unittest w odzielnym pliku

# rysowanie liczb (program) zapisanie i na macierz
from PIL import Image

class Obraz:
    def __init__(self, macierz):
        self.macierz = macierz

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

    def odzielenie_kolorow(self):
        obraz = self.macierz
        return [
            [[obraz[y][x][i] for x in range(len(obraz[0]))]
             for y in range(len(obraz))]
            for i in range(3)
        ]

    @staticmethod
    def stworz_macierz(wys, szer, wartosc=-1):
        return [[wartosc for _ in range(szer)] for _ in range(wys)]

    @staticmethod
    def konwolucja_2d(m, filtr):
        wys, szer = len(m), len(m[0])
        fwys, fszer = len(filtr), len(filtr[0])

        wynik = []

        for y in range(wys - fwys + 1):
            wiersz = []
            for x in range(szer - fszer + 1):
                s = 0
                for fy in range(fwys):
                    for fx in range(fszer):
                        s += m[y + fy][x + fx] * filtr[fy][fx]
                wiersz.append(s)
            wynik.append(wiersz)

        return wynik

    def mnoz_kanaly_przez_filtr(self, filtr):
        kanaly = self.odzielenie_kolorow()
        return [self.konwolucja_2d(k, filtr) for k in kanaly]

n2 = [
    [(0,0,0),(0,0,0),(0,0,0)],
    [(0,0,0),(9,9,9),(0,0,0)],
    [(0,0,0),(0,0,0),(0,0,0)],
    [(0,0,0),(0,0,0),(0,0,0)],
    [(0,0,0),(0,0,0),(0,0,0)]
]

filtr = [
    [-1, -1, -1],
    [-1,  8, -1],
    [-1, -1, -1]
]

obraz = Obraz(n2)
wynik = obraz.mnoz_kanaly_przez_filtr(filtr)

print(f"macierz: {n2}\nfiltr: {filtr}\nwynik: {wynik}")
