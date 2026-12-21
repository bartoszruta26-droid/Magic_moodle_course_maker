# 5.5. Macierz b w MR: trzy liczby na przekątnej to nie cała macierz

**Cel:** Z sześciu pól zrekonstruujesz symetryczną macierz b fikcyjnej klatki i sprawdzisz, czy dwie klatki mają identyczny opis w tych polach.

## Teoria

W DICOM MR Diffusion Macro kierunkowe uwrażliwienie na dyfuzję można opisać macierzą b. Przy `Diffusion Directionality = BMATRIX` wymagana jest `Diffusion b-matrix Sequence`. Ma ona sześć składowych: XX, XY, XZ, YY, YZ i ZZ. Wiersze i kolumny odpowiadają osiom X, Y, Z względem pacjenta. Symetria pozwala przepisać XY do YX, XZ do ZX i YZ do ZY. Nie oznacza natomiast, że wartości poza przekątną są zerowe albo że można je odtworzyć z XX, YY i ZZ.

## Rozwiązany przykład

W dwóch fikcyjnych klatkach zapisano XX = 400, YY = 400, ZZ = 0, XZ = 0 i YZ = 0. Tylko pole XY różni się: +100 w A i −100 w B.

| Klatka | Wiersz X | Wiersz Y | Wiersz Z |
|---|---|---|---|
| A | 400, +100, 0 | +100, 400, 0 | 0, 0, 0 |
| B | 400, −100, 0 | −100, 400, 0 | 0, 0, 0 |

Obie przekątne są identyczne, ale macierze nie: różni się zarówno pozycja XY, jak i symetryczna do niej pozycja YX. To porównanie pól metadanych, nie stwierdzenie różnicy między tkankami.

## Zadanie samodzielne

W klatce C podano kolejno XX = 300, XY = −80, XZ = 10, YY = 250, YZ = 25, ZZ = 100. Zapisz trzy wiersze. W wyciągu z klatki D widzisz pięć identycznych składowych, ale pola XY nie ma. Co można powiedzieć o zgodności całych macierzy?

### Odpowiedź i uzasadnienie

Wiersze C to **(300, −80, 10)**, **(−80, 250, 25)** i **(10, 25, 100)**. Bez XY w wyciągu klatki D nie można potwierdzić tożsamości macierzy. Symetria pozwala wywnioskować YX z XY, ale brakującej pary nie wylicza się z przekątnej. Najpierw należy sprawdzić pełny zapis źródłowy, zamiast wpisywać 0 lub kopiować wartość z C. Ćwiczenie nie dotyczy interpretacji wyniku MR u pacjenta.

Źródło: [DICOM PS3.3, C.8.13.5.9 — MR Diffusion Macro](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.13.5.9.html).
