# Moduł 72. Korekta pola a zmiana kryterium włączenia

**Cel:** rozdzielić zmianę wartości istniejącego rekordu od zmiany zbioru uwzględnionych rekordów. Wszystkie dane to fikcyjne karty warsztatowe.

W punkcie wyjścia mamy sześć zweryfikowanych kart z jednego dnia: C1–C4 „zaliczono”, C5–C6 „nie zaliczono”. Wszystkie sześć spełnia pierwotne kryterium włączenia.

| Wariant | Co się zmieniło? | Co raportować? |
| --- | --- | --- |
| A. Potwierdzono poprawkę C4 na „nie zaliczono”. | Jedno pole; wszystkie sześć kart nadal kwalifikuje się do analizy. | 3/6 według pierwotnego kryterium. |
| B. W osobnym wariancie, bez korekty A, przyjęto inne kryterium, które wyłącza C4. | Zmieniło się kryterium włączenia i skład zbioru. Wynik C4 pozostał taki sam. | 3/5 w nowym wariancie, obok 4/6 w pierwotnym. |
| C. Po korekcie A przeprowadzono dodatkowo wariant B. | Poprawiono wartość źródłową i osobno zmieniono skład. | 3/6 dla skorygowanych danych w podstawowej analizie, 3/5 po wyłączeniu C4. |

**Pytanie kontrolne:** Czy ten sam licznik 3 dowodzi, że A i B były tą samą operacją? Nie. W A karta jest uwzględniona z poprawionym polem, w B nie jest uwzględniona. Zachowaj osobno wersję danych i regułę analizy.

Zobacz też: [odzyskana karta a kopia już policzonej](modul-72-odzyskana-karta-a-duplikat.md).
