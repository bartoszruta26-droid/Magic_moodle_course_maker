# 5.5. Procent próbkowania a procent pola widzenia w fazie

**Cel:** rozpoznać, którą wielkość opisuje każdy z dwóch procentów w klasycznych metadanych MR, i wskazać ich różne mianowniki.

## Teoria

- **Percent Sampling** (0018,0093) opisuje procent linii macierzy akwizycji, które pozyskano. Liczymy udział linii względem macierzy.
- **Percent Phase Field of View** (0018,0094) opisuje stosunek wymiaru pola widzenia w kierunku kodowania fazy do wymiaru w kierunku kodowania częstotliwości. Liczymy stosunek dwóch długości.

Obie wartości mogą być wyrażone w procentach, ale nie są wymienne. Są to opcjonalne pola Type 3 w klasycznym module MR Image. Jeśli jednego nie podano, nie podstawiaj wartości drugiego. Sam jeden procent nie mówi też, którą metodą uzyskano obraz ani jaka jest jego jakość.

## Rozwiązany przykład

W wymyślonym zapisie pozyskano 120 z 200 linii. Pole widzenia ma 180 mm w kierunku fazy i 240 mm w kierunku częstotliwości. Procent próbkowania wynosi **60%**, a procent pola fazy **75%**. Pierwszą liczbę wyznacza 120/200, drugą 180/240. Gdyby pierwszy procent zniknął z metadanych, 75% nie byłoby jego zastępnikiem.

## Zadanie

| Fikcyjna seria | Linie pozyskane / linie macierzy | Pole fazy / pole częstotliwości |
|---|---:|---:|
| A | 192/240 | 160/200 mm |
| B | 180/240 | 160/200 mm |
| C | nie podano / 240 | 160/200 mm |

1. Uzupełnij obie wartości procentowe dla A i B.
2. Czy to, że dwa procenty w A są równe, pozwala zastosować tę samą zamianę w B?
3. Co można, a czego nie można obliczyć dla C?

## Odpowiedź i uzasadnienie

1. A: próbkowanie **80%**, pole fazy **80%**. B: próbkowanie **75%**, pole fazy **80%**.
2. Nie. Równość w A wynika z samych liczb; znaczenie i mianownik pól nadal są różne. B daje kontrprzykład.
3. Dla C można wyliczyć **80% pola fazy**. Procent próbkowania pozostaje nieustalony. Nie wolno z 80% pola widzenia odtwarzać brakującej liczby linii.

To ćwiczenie z czytania fikcyjnych metadanych, bez ustawiania aparatu, oceny jakości konkretnego badania lub decyzji klinicznych. Źródło: [DICOM PS3.3, klasyczny MR Image Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.3.html#table_C.8-4).
