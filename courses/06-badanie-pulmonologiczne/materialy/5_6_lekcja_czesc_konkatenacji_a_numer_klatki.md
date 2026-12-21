# 5.6. DICOM: numer części a przesunięcie numeracji klatek

**Cel:** przeliczyć lokalny numer klatki na numer logiczny w konkatenacji, czyli w grupie części jednego obrazu wieloklatkowego.

## Teoria

Jedna konkatenacja może obejmować kilka instancji DICOM o tym samym Concatenation UID (0020,9161). In-concatenation Number (0020,9162) wskazuje kolejność **części**, zaczynając od 1. Concatenation Frame Offset Number (0020,9228) określa przesunięcie numeracji **klatek**, zaczynając od 0 dla pierwszej części. Jeśli liczymy lokalne klatki od 1, do numeru lokalnego dodajemy przesunięcie i otrzymujemy numer logiczny klatki. To nie jest położenie przestrzenne ani czas akwizycji.

## Rozwiązany przykład

W fikcyjnej konkatenacji pierwsza część ma cztery klatki i offset 0. Druga ma dwie klatki i offset 4. Lokalna klatka 2 z drugiej części to klatka logiczna 4 + 2 = 6, nie 2 + 2 = 4. Numer części 2 nie mówi, ile klatek zapisana miała pierwsza część.

## Zadanie samodzielne

Z fikcyjnej konkatenacji odczytano część 1 (offset 0, pięć klatek) i część 3 (offset 9, cztery klatki). Obie mają ten sam Concatenation UID. Części 2 nie otrzymano.

1. Jakie zakresy numerów logicznych mamy do dyspozycji?
2. Który numer logiczny ma lokalna klatka 3 z części 3?
3. Czy można traktować pierwszy obraz z części 3 jako bezpośrednio kolejny po ostatnim obrazie z części 1?

## Odpowiedź i uzasadnienie

Zakresy to 1–5 i 10–13. Lokalna klatka 3 z części 3 ma numer 9 + 3 = 12. Między dostępnymi zakresami brakuje klatek logicznych 6–9, więc nie należy przeliczać kolejności tylko według plików, które udało się odczytać. Numery nie mówią, jaki upłynął czas ani co jest na brakujących obrazach.

Źródło: [DICOM PS3.3 §C.7.6.16, Multi-frame Functional Groups Module](https://dicom.nema.org/medical/dicom/current/output/chtml/part03/sect_C.7.6.16.html). Przykładowe dane nie pochodzą z rzeczywistego badania.
