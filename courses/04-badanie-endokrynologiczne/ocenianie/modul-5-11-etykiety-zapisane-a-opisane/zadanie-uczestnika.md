# 5.11. Zadanie: etykieta w mapie a pozycja w słowniku (8 pkt)

**Cel:** sprawdzisz dwie fikcyjne mapy DICOM typu `LABELMAP` pod kątem zgodności numerów zapisanych w obrazie z opisem segmentów.

## Teoria i przykład

W mapie etykiet liczba w komórce wskazuje numer segmentu. DICOM wymaga opisu każdego numeru występującego w danych, również 0, jeśli zostało użyte. Opis segmentu może natomiast istnieć, mimo że mapie nie przypisano żadnej komórki z tym numerem. Źródło: [DICOM PS3.3, C.8.20.2.3.3](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.20.2.3.html#sect_C.8.20.2.3.3).

Przykład: wartości mapy to 2, 2 i 6, a opisy mają numery 2, 6 i 8. Każda użyta wartość ma opis, więc ta kontrola przechodzi. Nie można jednak powiedzieć, że segment 8 występuje w mapie.

## Do wykonania

Dwie fikcyjne mapy zawierają po cztery komórki. To całe dane, nie próbka większego obrazu.

| Mapa | Wartości komórek | Numery w opisach segmentów |
|---|---|---|
| A | 0, 3, 3, 7 | 0, 3, 7, 9 |
| B | 0, 3, 5, 5 | 3, 5, 9 |

1. Dla A podaj użyte numery i oceń tę kontrolę zgodności opisów.
2. Dla B podaj użyte numery, wskaż brak i wyjaśnij, dlaczego nie wolno po prostu pominąć wartości 0.
3. Dla każdej mapy powiedz, czy numer 9 występuje w danych. Uzasadnij.
4. Napisz, o co poprosisz autora B i czego nie ustalisz na podstawie samego słownika.

Sprawdzasz jedno wymaganie formatu, a nie pełną zgodność DICOM ani obraz kliniczny.
