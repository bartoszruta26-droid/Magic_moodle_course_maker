# 4.1. Zmiana serii odczynnika: mała średnia nie wyklucza rozbieżności

[Wróć do programu](../course.md) · Czas: około 15 minut  
Powiązana lekcja: [Kalibrator a niezależna kontrola](4_1_lekcja_kalibrator_a_niezalezna_kontrola.md).

## Cel

Na fikcyjnych parach porównasz odczyty ze starej i nowej serii i wyjaśnisz, dlaczego sama średnia różnica może ukryć odchylenia.

## Teoria

Seria odczynnika to oznaczona partia tego samego materiału. Przy porównaniu odczytów z różnych serii potrzebne jest powiązanie tego samego materiału z oboma wynikami. Jeśli zestawisz różne próbki, nie oddzielisz zmiany serii od różnic między próbkami. CLSI EP26 omawia ocenę zmian pomiędzy seriami; poniższy rachunek jest uproszczonym ćwiczeniem, nie zastępuje procedury laboratorium.

Dla każdej pary policz **nowa seria minus stara seria**. Średnia ze znakiem opisuje kierunek netto: dodatnie i ujemne różnice mogą się znieść. Dlatego osobno sprawdź różnice par i ich wielkości. Brak jednej strony pary nie oznacza braku różnicy.

## Rozwiązany przykład

| Fikcyjna karta | Stara seria | Nowa seria | Różnica |
|---|---:|---:|---:|
| P | 20 | 24 | +4 |
| Q | 80 | 76 | −4 |

Średnia różnica to **0**, lecz obie pary różnią się o **4 jednostki**. Nie stwierdzamy zgodności na podstawie samego zera średniej.

## Zadanie do samodzielnego wykonania

| Fikcyjna karta | Stara seria | Nowa seria |
|---|---:|---:|
| A | 15 | 18 |
| B | 45 | 45 |
| C | 90 | 87 |
| D | 120 | nie odczytano |

1. Oblicz różnice w kompletnych parach. Oblicz ich średnią ze znakiem i największą różnicę bezwzględną.
2. Czy średnia zero pozwala opisać nową serię jako „taką samą w każdej karcie”? Co napiszesz zamiast tego?
3. Jak odnotujesz D? Czy ustawienie nieodczytanej wartości na 120 jest dopuszczalne?

## Odpowiedź i uzasadnienie

1. **+3, 0 i −3**. Średnia wynosi **0**, a największa różnica bezwzględna **3**.
2. Nie. „W trzech kompletnych parach średnia różnica wyniosła 0; pojedyncze różnice wyniosły +3, 0 i −3”. To opis danych, nie decyzja o dopuszczeniu serii.
3. „Karta D: nowego odczytu nie ma; para niepełna”. Wpisanie 120 wymusiłoby niezaobserwowaną zgodność i zmieniło zbiór porównywanych par.

Wszystkie liczby są umowne. Ćwiczenie nie zawiera progów laboratoryjnych ani instrukcji analitycznych.

Źródło: [CLSI EP26, User Evaluation of Acceptability of a Reagent Lot Change](https://clsi.org/shop/standards/ep26/).
