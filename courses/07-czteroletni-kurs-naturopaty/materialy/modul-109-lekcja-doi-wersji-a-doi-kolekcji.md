# Moduł 109. Którą wersję zbioru cytować w projekcie końcowym?

**Cel:** dobrać identyfikator tak, żeby czytelnik mógł odtworzyć obliczenie lub znaleźć rozwijaną kolekcję.

## Teoria

W Zenodo konkretna wersja plików ma własny DOI. Osobny identyfikator całej kolekcji wersji (Concept DOI) prowadzi do najnowszej wersji. Jeśli wykres korzystał z pliku sprzed aktualizacji, odsyłacz do całej kolekcji może kiedyś otworzyć inny plik niż ten użyty do obliczeń. W metodach przy wykresie warto wskazać identyfikator konkretnej wersji, nazwę pliku oraz regułę liczenia. Odsyłacz do całej kolekcji może służyć jako punkt startu osobie szukającej najnowszych materiałów. [Dokumentacja Zenodo: wersjonowanie DOI](https://support.zenodo.org/help/en-gb/1-upload-deposit/97-what-is-doi-versioning).

## Rozwiązany przykład

W fikcyjnym projekcie wersja 1 ma cztery wiersze z wartościami 2, 4, 6 i 8; wykres pokazuje średnią 5. W wersji 2 dopisano wartość 10, więc średnia wzrosła do 6. Przy wykresie należy wskazać DOI **wersji 1** i plik `wyniki.csv`, obok zapisu „średnia z czterech wierszy danych”. Adres kolekcji można dodać w spisie materiałów. Nowsza średnia nie dowodzi błędu starego wykresu: obliczenia wykorzystują różne wejścia.

## Ćwiczenie samodzielne

Wszystkie identyfikatory poniżej są symboliczne, nie są prawdziwymi DOI.

| Identyfikator | Co oznacza | Liczba zgłoszeń spełniających regułę / wszystkie |
|---|---|---:|
| DOI-A | wersja użyta w raporcie | 18/24 |
| DOI-B | kolejna wersja, obecnie najnowsza | 24/40 |
| DOI-K | kolekcja wszystkich wersji | prowadzi do najnowszej wersji |

1. Ułóż zdanie w metodach, które pozwoli odtworzyć wskaźnik z raportu. Przyjmij nazwę `dane-projektu.csv`.
2. Który identyfikator podasz w instrukcji „znajdź najnowszą wersję zbioru”?
3. Oblicz oba odsetki. Czy osoba, która uzyskała nowszy odsetek, wykazała błąd w pierwotnym rachunku?

## Odpowiedź i uzasadnienie

1. „Na podstawie pliku `dane-projektu.csv` z wersji DOI-A podzielono 18 zgłoszeń spełniających regułę przez 24 zgłoszenia ogółem”. W prawdziwym projekcie podaj też samą regułę kwalifikacji.
2. **DOI-K**, jeśli celem instrukcji jest znalezienie najnowszej wersji także po przyszłej zmianie. **DOI-B** wskazywałby dokładnie obecną wersję, nie wszystkie przyszłe.
3. **75% i 60%**. To wyniki dla odmiennych wersji. Żeby ocenić pierwotny rachunek, trzeba odtworzyć go na DOI-A z tą samą regułą, a nie po prostu przyjąć nowszy plik.

Ćwiczenie nie wymaga publikacji, otwierania konta ani przesyłania danych. Używa wyłącznie liczb fikcyjnych.
