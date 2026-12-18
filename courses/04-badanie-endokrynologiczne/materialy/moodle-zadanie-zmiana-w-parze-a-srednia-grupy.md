# Zadanie Moodle: zmiana w parze a różnica średnich

**Powiązanie:** moduł 4.12, dokumentowanie i interpretacja wyników. **Cel:** obliczysz zmianę tylko dla sparowanych obserwacji i wyjaśnisz, dlaczego różnica średnich z dwóch różnych zbiorów nie odpowiada na to samo pytanie.

## Teoria i przykład

Para to dwa odczyty tego samego obiektu. Gdy chcemy opisać zmianę obiektu, odejmujemy pierwszy odczyt od drugiego w tej parze. Jeśli z pierwszej i drugiej kolumny wyliczymy średnie dla różnych zestawów obiektów, zmiana składu może wpłynąć na różnicę średnich. Przykład: X ma odczyty 10 i 12, Y ma 20 i brak drugiego odczytu. Zmiana X wynosi +2. Różnica średnich dostępnych odczytów to 12 − 15 = −3, ale nie jest to oszacowanie zmiany X i Y.

## Polecenie

Poniżej są odczyty z fikcyjnego symulatora. Wszystkie liczby mają tę samą jednostkę umowną.

| Obiekt | Pierwszy odczyt | Drugi odczyt |
|---|---:|---:|
| A | 12 | 15 |
| B | 18 | 19 |
| C | 30 | brak |

1. Wskaż kompletne pary i oblicz ich zmiany w kierunku „drugi minus pierwszy”.
2. Podaj średnią zmianę dla kompletnych par.
3. Osobno oblicz średnie wszystkich dostępnych odczytów w obu kolumnach i ich różnicę w tym samym kierunku.
4. Zapisz, dlaczego znaki obu wyników są różne i czego nie ustalono o C.

## Klucz

1. A: 15 − 12 = **+3**. B: 19 − 18 = **+1**. C nie ma kompletnej pary.
2. (3 + 1) ÷ 2 = **+2**.
3. Pierwsza kolumna: (12 + 18 + 30) ÷ 3 = **20**. Druga: (15 + 19) ÷ 2 = **17**. Różnica: 17 − 20 = **−3**.
4. Pierwsza średnia uwzględnia C, druga nie. Wśród kompletnych par odczyty wzrosły. Nie da się obliczyć zmiany C ani średniej indywidualnych zmian wszystkich trzech obiektów bez dodatkowych danych lub jawnych założeń.

## Kryteria: 8 punktów

- Zmiany A i B: po 1 pkt; poprawna średnia zmian: 1 pkt.
- Dwie średnie kolumn i poprawna różnica: po 1 pkt.
- Rozpoznanie zmiany składu i zastrzeżenie o C: po 1 pkt.

Dane są fikcyjne. Nie stosuje się tu przedziałów referencyjnych ani progów klinicznych.

- [Program kursu: moduł 4.12](../course.md)
- [NIST/SEMATECH: porównywanie sparowanych obserwacji](https://www.itl.nist.gov/div898/handbook/toolaids/pff/E-Handbook.pdf#page=2056)
