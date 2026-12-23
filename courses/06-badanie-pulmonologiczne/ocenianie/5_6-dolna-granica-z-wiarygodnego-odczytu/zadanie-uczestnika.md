# 5.6. Skąd wiadomo, że istnieje co najmniej sześć klatek? (8 pkt)

**Cel:** odróżnić potwierdzenie istnienia klatki w instancji od samego wystąpienia numeru w odsyłaczu lub interfejsie.

## Teoria i przykład rozwiązany

Numery klatek w odsyłaczu DICOM odnoszą się do wskazanej instancji i zaczynają się od 1. Jeżeli wiarygodny test odczytał rzeczywistą klatkę numer 6 w konkretnej instancji, można wywnioskować, że ma ona co najmniej sześć klatek. Sam odsyłacz z numerem 6 pozostaje twierdzeniem do sprawdzenia. Sześć wierszy w interfejsie może natomiast oznaczać powtórzone prezentacje jednej klatki.

Przykład: w szkolnej makiecie źródło potwierdza klatkę 4 instancji S. To podstawa dla N ≥ 4, nawet jeśli nie wiadomo, ile klatek ma cały obraz. Nie oznacza to, że wszystkie cztery odebrano.

## Zadanie

W fikcyjnym teście dostępne są trzy karty, bez potwierdzonej dokładnej liczby klatek:

| Karta | Obserwacja |
|---|---|
| A | Wiarygodny odczyt klatki 6 instancji X. |
| B | W odsyłaczu do instancji Y wpisano 6, lecz niczego nie odczytano. |
| C | Widok pokazuje sześć wierszy instancji Z; każdy powtarza klatkę 1, której odczyt potwierdzono. |

1. Dla każdej karty podaj największą dolną granicę liczby klatek wynikającą z obserwacji albo zapisz, że nie potwierdzono użytecznej granicy.
2. Czy na podstawie A można potwierdzić istnienie klatki 7 albo fakt odczytania wszystkich pierwszych sześciu?
3. Co należy sprawdzić w B i C, aby ustalić pełną liczbę klatek?

Źródło: [DICOM PS3.3, C.18.4](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.18.4.html). Wyłącznie fikcyjne dane.
