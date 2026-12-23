# 7.1. Zero na wyświetlaczu a zero w mianowniku

**Cel:** Rozpoznasz, kiedy „0,0” oznacza jedynie zaokrąglony odczyt i kiedy można podać zakres ilorazu.

## Teoria

W makiecie trenażera zapis do jednej cyfry po przecinku nie odróżnia dokładnego zera od małych wartości dodatnich. Jeżeli wykres albo tabela pokazuje 0,0 w mianowniku, nie wpisuj zera jako wyniku dzielenia. Jeśli znasz jedynie przedział mianownika obejmujący zero, nie otrzymasz jednego skończonego przedziału ilorazu przez zwykłe dzielenie przedziałów. Jeśli niezależna informacja daje dodatnią dolną i górną granicę mianownika, możesz obliczyć granice ilorazu. Dla ustalonego dodatniego licznika większy mianownik daje mniejszy iloraz.

## Przykład rozwiązany

Fikcyjny licznik wynosi dokładnie 0,4 j.u., a ekran pokazuje mianownik 0,0 j.u. Zarówno dokładne 0, jak i źródłowe 0,02 mogą dać ten sam napis. Jeżeli osobny zapis potwierdza, że mianownik mieści się między 0,02 i 0,04 włącznie, iloraz mieści się między **0,4/0,04 = 10** i **0,4/0,02 = 20**. Bez tej dodatniej granicy nie przypisujemy ilorazowi zakresu 10–20.

## Ćwiczenie samodzielne

Licznik innej fikcyjnej próby to dokładnie 0,6 j.u. Zwykły ekran znów pokazuje mianownik 0,0. Oceń trzy oddzielne sytuacje: A, zapis źródłowy potwierdza dokładnie 0; B, mamy tylko wartość z ekranu oraz informację, że odczyty są nieujemne i zaokrąglone do dziesiątych; C, techniczny rejestr ogranicza mianownik do 0,03–0,04 włącznie. Napisz, co można wpisać o ilorazie w każdej z nich.

## Odpowiedź i uzasadnienie

- **A:** iloraz nie jest określony, bo mianownik wynosi dokładnie zero.
- **B:** iloraz nieustalony. Wyświetlone 0,0 pasuje do zera i do dodatnich wartości; nie wiadomo nawet, czy dzielenie jest określone.
- **C:** iloraz jest od **15 do 20**, z dolną granicą przy 0,04 i górną przy 0,03. Wynik wynika z granic technicznego zapisu, nie z liczby 0,0 na ekranie.

Źródło: [NIST DLMF, §3.1, arytmetyka przedziałowa](https://dlmf.nist.gov/3.1.ii). Fikcyjna makieta służy ćwiczeniu wnioskowania, nie ocenie badania ani porównywaniu rzeczywistych przepływów.
