# Zadanie oceniane: ile zmian przesuwa wynik przez próg p?

**Cel:** Odczytasz indeks kruchości wyniku dwuwartościowego i wyjaśnisz, czego nie mówi on o wielkości efektu. **Maksimum: 8 pkt.**

## Przypomnienie i rozwiązany przykład

Indeks kruchości z tej lekcji dotyczy porównania dwóch grup, gdy wyjściowo p < 0,05 w dwustronnym dokładnym teście Fishera. W grupie z mniejszą liczbą zdarzeń zmieniamy po jednym wyniku „bez zdarzenia” w „zdarzenie”, bez zmiany liczebności grup. Po każdym kroku ponownie odczytujemy p. Szukamy najmniejszej liczby zmian dającej p ≥ 0,05.

**Przykład:** w fikcyjnej grupie A odnotowano 1/20 zdarzeń, w B 8/20. Wyjściowo p ≈ 0,0197. Po zmianie jednego wyniku w A jest 2/20, w B nadal 8/20, a p ≈ 0,0648. Indeks wynosi **1**. To próba wrażliwości wyniku obliczenia, nie poprawianie rzeczywistych danych.

## Samodzielne zadanie

W innym fikcyjnym porównaniu A zaczyna od 2/20 zdarzeń, a B od 10/20. Użyj tabeli gotowych wyników dwustronnego testu Fishera:

| Liczba zdarzeń w A | Liczba zdarzeń w B | p |
| ---: | ---: | ---: |
| 2 | 10 | 0,0138 |
| 3 | 10 | 0,0407 |
| 4 | 10 | 0,0958 |

1. Wskaż grupę, w której należy zmieniać status, i zapisz pełną tabelę „zdarzenie / brak zdarzenia” w pierwszym wierszu, dla którego p ≥ 0,05.
2. Podaj indeks i wykaż, dlaczego mniejsza liczba zmian nie wystarcza.
3. Osoba czytająca raport mówi: „Po tych zmianach nie ma różnicy między grupami”. Oblicz bezwzględną różnicę odsetków w wierszu z pytania 1 i popraw to zdanie.

**Źródło:** [Walsh i wsp., pierwotna praca o Fragility Index](https://pubmed.ncbi.nlm.nih.gov/24508144/). Dane są fikcyjne; nie wyciągaj z nich wniosków o leczeniu.
