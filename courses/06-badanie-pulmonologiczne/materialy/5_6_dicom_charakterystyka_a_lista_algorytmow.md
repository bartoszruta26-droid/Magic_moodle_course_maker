# 5.6. Jedna charakterystyka obrazu a kilka wpisów algorytmu

**Cel:** Policz elementy DICOM na właściwym poziomie drzewa i nie myl liczby algorytmów z liczbą obrazów lub źródeł.

## Teoria
W wieloenergetycznym CT sekwencja charakterystyki `(0018,9364)`, jeśli występuje, zawiera jeden element. W tym elemencie może się znajdować opcjonalna sekwencja algorytmów pochodzenia `(0022,1612)`, która dopuszcza jeden lub więcej elementów. Jedna charakterystyka może więc zawierać kilka opisów algorytmów. Liczba opisów nie określa liczby obrazów wejściowych, detektorów ani wyjściowych ramek.

## Przykład rozwiązany
Fikcyjna ramka VMI ma jedną charakterystykę z energią równoważną 68 keV. W środku są dwa wpisy algorytmów: A i B. Na poziomie charakterystyki liczymy jeden element, na poziomie algorytmów dwa. Te liczby nie pozwalają stwierdzić, czy wykorzystano jeden obraz wejściowy czy więcej.

## Ćwiczenie samodzielne
Sprawdź jedynie warunek liczebności i podane pola, nie cały obiekt.

| Wyciąg | Typ ramki | Elementy (0018,9364) | Wpisy (0022,1612) | Energia równoważna |
|---|---|---:|---|---|
| A | VMI | 1 | brak sekwencji | 71 keV |
| B | VMI | 2 | po jednym w każdym elemencie | 71 keV w obu |
| C | VMI | 1 | 3 wpisy | 71 keV |

Wskaż, który wyciąg narusza regułę liczebności oraz czy dla C da się policzyć wejścia rekonstrukcji. Załóż, że tabela wiernie podaje te pola z pełnych metadanych ramki.

## Odpowiedź i uzasadnienie
- **A:** pokazane pola nie naruszają omawianej reguły; sekwencja algorytmów jest opcjonalna.
- **B:** dwie charakterystyki w jednej sekwencji naruszają limit jednego elementu. Zgodne wartości energii nie usuwają tej niezgodności.
- **C:** jedna charakterystyka i trzy wpisy algorytmów są zgodne z omawianą liczebnością. Nie można z niej policzyć obrazów wejściowych. Potrzebne byłyby informacje o powiązaniach i źródłach.

Źródło: [DICOM PS3.3, C.8.15.3.12](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.8.15.3.12.html). Dane są fikcyjne; nie oceniamy jakości obrazu ani przydatności do rozpoznania.
