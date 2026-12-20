# Zadanie 5.11. Kod jednostki w DICOM NUM a tekst na ekranie

**Cel:** rozpoznasz jednostkę po zakodowanej parze i sprawdzisz, kiedy można porównać dwie liczby. Maksymalnie **8 punktów**.

## Teoria i rozwiązany przykład

W zapisie DICOM SR typu NUM, jeśli sekwencja wartości zawiera element z pomiarem, ten element zawiera jedną kodowaną jednostkę. W tym ćwiczeniu kod identyfikujemy przez parę: schemat `UCUM` i wartość kodu. `Code Meaning` to opis dla człowieka, nie klucz do grupowania lub przeliczania. Opisy kodu mogą różnić się np. wskutek tłumaczenia; sprzeczna etykieta jest problemem do wyjaśnienia, nie poleceniem podmiany jednostki.

Przykład: `6`, schemat `UCUM`, kod `mm`, opis „milimetr” oznacza 6 mm. Po konwersji daje 0,6 cm. Nie wystarczy zamienić tekstu „milimetr” na „centymetr”, pozostawiając wartość i kod bez zmian.

## Zadanie

W fikcyjnym modelu porównujesz zapisy tej samej wielkości długości. Przykład D zawiera celowy błąd.

| Zapis | Numeric Value | Schemat | Kod jednostki | Code Meaning |
|---|---:|---|---|---|
| A | 12 | UCUM | mm | milimetr |
| B | 12 | UCUM | mm | millimeter |
| C | 1,2 | UCUM | cm | centymetr |
| D | 12 | UCUM | mm | centymetr |

1. Czy A i B mają ten sam kod jednostki? Podaj parę, której użyjesz do porównania. **(2 pkt)**
2. Czy A i C opisują tę samą długość? Pokaż konwersję. **(2 pkt)**
3. Co wykryjesz w D i jak postąpisz przed automatycznym użyciem zapisu? **(2 pkt)**
4. Czy zapis `Numeric Value = 12` wraz z tekstem „milimetr” poza sekwencją jest pełnym zapisem pomiaru, jeśli brakuje kodowanej jednostki? **(2 pkt)**
