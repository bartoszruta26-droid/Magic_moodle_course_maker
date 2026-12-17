# 4.5. Gęsty zapis nie oznacza szybkiej odpowiedzi czujnika

[Wróć do rozdziału 4.5](../4_5_pletyzmografia_i_ocena_objetosci_pluc.md) · [Karta ćwiczeń MBW](4_5_karta_odpowiedz_probkowanie_mbw.csv)

## Cel
W dwóch fikcyjnych zapisach odróżnisz odstęp między próbkami od czasu, po którym wskazanie po skoku osiąga umówiony poziom.

## Teoria
Wyobraź sobie symulator, który zmienia sygnał wejściowy z 0 na 10 jednostek w chwili 0 ms. Wskazanie czujnika nie musi od razu pokazać 10. Częstotliwość próbkowania mówi, jak często system zapisuje wskazanie; odpowiedź mówi, jak szybko zmienia się samo wskazanie. W tej lekcji patrzymy tylko na pierwszą zapisaną wartość co najmniej 9, czyli 90% umownego skoku od 0 do 10. To nie jest pełna procedura wyznaczania charakterystyki aparatu.

## Przykład rozwiązany
Rejestrator zapisuje pomiar co 20 ms, czyli 50 razy w sekundzie. Przy 60 ms zapis pokazuje 8, przy 80 ms pokazuje 9. **Pierwszy odczyt spełniający warunek pochodzi z 80 ms**, choć rzeczywiste przekroczenie progu mogło nastąpić między 60 a 80 ms. Odstęp próbkowania nadal wynosi 20 ms. Te dwie liczby odpowiadają na różne pytania.

## Praktyka
Poniższe dwa zapisy dotyczą tego samego umownego skoku od 0 do 10. W obu zakładamy narastanie sygnału bez cofania się.

| Model | Zapis co | Ostatni zapis poniżej 9 | Pierwszy zapis z wartością co najmniej 9 |
| --- | ---: | --- | --- |
| A | 5 ms | 95 ms: 8,8 | 100 ms: 9,1 |
| B | 20 ms | 40 ms: 8,6 | 60 ms: 9,2 |

1. Oblicz liczbę próbek na sekundę każdego rejestratora.
2. Wskaż przedział, w którym każde wskazanie przekroczyło lub osiągnęło 9. Który czujnik odpowiedział szybciej w tym modelu?
3. Zmieniasz w A wyłącznie częstość zapisu na dwukrotnie większą. Czy tym samym skracasz fizyczną odpowiedź czujnika?

## Odpowiedzi z uzasadnieniem

1. **A: 200 Hz, B: 50 Hz.** Jedna sekunda to 1000 ms, więc dzielimy 1000 przez odstęp między próbkami.
2. **A: po 95 ms, najpóźniej w 100 ms; B: po 40 ms, najpóźniej w 60 ms.** Przedziały się nie pokrywają. W modelu szybszy jest B mimo rzadszego zapisu.
3. **Nie.** Częstszy zapis może wężej wyznaczyć chwilę osiągnięcia 9, ale bez zmiany samego czujnika nie przyspiesza jego odpowiedzi.

Standard ERS/ATS dla MBW, czyli pomiaru metodą wielooddechowego wypłukiwania gazu, odrębnie opisuje czas narastania sygnału analizatora i częstotliwość próbkowania. W zadaniu wartości są fikcyjne. Nie oceniają zgodności urządzenia ze standardem, jakości wyniku pacjenta ani nie służą do kalibracji lub samodzielnego przeprowadzania badania.

Źródło: [ERS/ATS, Technical standard for measurement of lung volumes, 2023, część MBW: Equipment](https://publications.ersnet.org/content/erj/62/4/2201519).
