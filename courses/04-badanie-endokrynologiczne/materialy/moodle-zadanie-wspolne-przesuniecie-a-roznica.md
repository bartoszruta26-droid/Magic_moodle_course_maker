# Zadanie oceniane · Endokrynologia 4.1. Kiedy odejmowanie usuwa wspólne przesunięcie?

**Cel:** na fikcyjnych danych oddzielisz stałe przesunięcie wspólne dla dwóch odczytów od zmiany przesunięcia między odczytami. **Punktacja: 8 pkt.**

## Przypomnienie teorii

W modelu papierowym odczyt = wartość modelowa + przesunięcie. Jeżeli to samo przesunięcie dodano do dwóch odczytów, to przy liczeniu różnicy „później minus wcześniej” oba przesunięcia znoszą się. Jeśli przesunięcia są różne, różnica odczytów zawiera również zmianę przesunięcia. Zniesienie jednego wspólnego składnika nie dowodzi poprawności pojedynczych odczytów ani nie usuwa innych błędów.

## Rozwiązany przykład

Wartości modelowe to 7 i 10 pkt. Przy wspólnym przesunięciu +2 odczyty to 9 i 12 pkt, a różnica nadal wynosi 3 pkt. Gdyby pierwszy pomiar przesunięto o +2, a drugi o +5, odczyty 9 i 15 różniłyby się o 6 pkt. Połowa tej różnicy pochodziłaby z modelowej zmiany, a połowa ze zmiany przesunięcia.

## Zadanie

Karty dotyczą modelowego wskaźnika laboratoryjnego. Nie ma innych błędów niż wskazane stałe przesunięcia. Wartości podano w punktach.

| Karta | Odczyt wcześniejszy | Odczyt późniejszy | Przesunięcie wcześniej | Przesunięcie później |
| --- | ---: | ---: | ---: | ---: |
| A | 15 | 20 | +3 | +3 |
| B | 15 | 20 | +3 | +5 |
| C | 15 | 20 | +3 | nieznane |

1. Podaj różnicę widoczną w odczytach na wszystkich trzech kartach.
2. Dla A i B oblicz wartości modelowe i ich różnicę.
3. Dla C napisz, czego nie można wyliczyć, i odnieś się do zdania „Skoro wcześniejsze przesunięcie to +3, późniejszy pomiar też na pewno ma +3”.

## Klucz z uzasadnieniem

1. Na wszystkich kartach różnica odczytów to **+5 pkt**.
2. **A:** 15 − 3 = 12 i 20 − 3 = 17, więc różnica modelowa to **+5 pkt**. Wspólne przesunięcie znosi się. **B:** 15 − 3 = 12 i 20 − 5 = 15, więc różnica modelowa to **+3 pkt**. Pozostałe 2 pkt w różnicy odczytów wynikają ze zmiany przesunięcia.
3. **C:** można wyliczyć wcześniejszą wartość modelową 12, ale nie późniejszą ani ich różnicę. Nie ma podstaw, aby utrzymać +3 dla drugiego odczytu. W raporcie rozdziel „odczyty różnią się o 5” od „różnica modelowa nieustalona”.

## Kryteria oceny

| Kryterium | Punkty |
| --- | ---: |
| Wspólna różnica odczytów +5 pkt | 1 |
| A: obie wartości modelowe i różnica +5 pkt | 2 |
| B: obie wartości modelowe i różnica +3 pkt | 2 |
| Wyjaśnienie, skąd 2 dodatkowe punkty na karcie B | 1 |
| C: wskazanie obu brakujących wielkości i odrzucenie założenia +3 | 2 |

Punkty są fikcyjne. Nie stosuj tego rachunku do samodzielnego korygowania wyników klinicznych. Ćwiczenie dotyczy jednego składnika różnicy, a nie pełnego oszacowania niepewności.

**Źródło ogólnej zasady:** [NIST TN 1297, Appendix A: Law of Propagation of Uncertainty](https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty).
