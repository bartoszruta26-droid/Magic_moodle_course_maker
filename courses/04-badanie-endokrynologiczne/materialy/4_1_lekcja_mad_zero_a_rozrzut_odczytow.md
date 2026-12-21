# 4.1. Zerowa mediana odchyleń nie oznacza identycznych odczytów

**Cel:** Policzysz medianę bezwzględnych odchyleń od mediany (MAD) i wskażesz, co może przeoczyć sam ten wskaźnik.

## Teoria

Najpierw uporządkuj odczyty i znajdź ich medianę. Dla każdej wartości policz odległość od mediany bez znaku. Mediana tych odległości to MAD w wersji bez przeskalowania. Od pojedynczego dalekiego odczytu MAD zmienia się zwykle mniej niż rozstęp, czyli maksimum minus minimum. Te dwie miary odpowiadają na różne pytania: jedna opisuje typową odległość od środka, druga odległość między skrajnościami.

## Rozwiązany przykład

W fikcyjnym sprawdzianie aparatury odczyty 9, 10, 10, 11 i 12 mają medianę 10. Uporządkowane odległości to 0, 0, 1, 1, 2, więc **MAD = 1**, a rozstęp wynosi **3**. Po zamianie 12 na 50 odległości to 0, 0, 1, 1, 40. **MAD nadal wynosi 1**, ale rozstęp rośnie do **41**. W raporcie nie warto pomijać tego, co stało się na krańcach.

## Zadanie samodzielne

Porównaj dwie serie odczytów: A = 6, 8, 8, 8, 20 oraz B = 6, 7, 8, 9, 20. Podaj medianę, MAD i rozstęp każdej. Czy zerowy MAD wystarcza do stwierdzenia, że wszystkie odczyty w serii A są identyczne?

### Odpowiedź i uzasadnienie

Obie serie mają medianę **8** i rozstęp **14**. W A odległości po uporządkowaniu to 0, 0, 0, 2, 12, więc **MAD = 0**. W B to 0, 1, 1, 2, 12, więc **MAD = 1**. Zerowy MAD w A wynika z powtórzenia mediany w środku odczytów. Wartości 6 i 20 wciąż różnią się od 8. Najpierw obejrzyj pojedyncze odczyty i warunki pomiaru, zamiast uznawać wskaźnik 0 za brak zmienności całej serii.

Źródło: [NIST/SEMATECH, Measures of Scale](https://itl.nist.gov/div898/handbook/eda/section3/eda356.htm). Dane są fikcyjne, bez progów klinicznych lub decyzji o pacjencie.
