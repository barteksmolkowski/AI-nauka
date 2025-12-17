from macierzRGB import MacierzRGB
def test(func):
    def wrapper(*args, **kwargs):
        wynik = func(*args, **kwargs)
        if wynik:
            print(f"Test {func.__name__} wyszedł pozytywnie.")
    return wrapper

@test
def test_generate_random_matrix_of_tuples():
    macierz = MacierzRGB.generate_random_matrix_of_tuples(2, 2, 3, 0, 5, 1)
    assert macierz.wys == 2, "Wysokość macierzy powinna być 2"
    assert macierz.szer == 2, "Szerokość macierzy powinna być 2"
    for row in macierz.dane:
        for el in row:
            assert len(el) == 3, "Każdy element powinien być krotką o długości 3"
            for val in el:
                assert 0 <= val <= 5, "Wartość powinna być w zakresie 0-5"
    return True

@test
def test_dot_product():
    m1 = [[(1,2), (3,4)], [(5,6), (7,8)]]
    m2 = [[(2,1), (0,1)], [(1,0), (1,1)]]
    wynik = MacierzRGB.dot_product(m1, m2)
    expected = [[(2,2), (0,4)], [(5,0), (7,8)]]
    assert wynik == expected, f"Dot product jest niepoprawny: {wynik}"

    return True

@test
def test_matrix_multiplication():
    A = [[1,2], [3,4]]
    B = [[5,6], [7,8]]
    wynik = MacierzRGB.matrix_multiplication(A, B)
    expected = [[19, 22], [43, 50]]
    assert wynik == expected, f"Mnożenie macierzy jest niepoprawne: {wynik}"

    return True

if __name__ == "__main__":
    test_generate_random_matrix_of_tuples()
    test_dot_product()
    test_matrix_multiplication()
