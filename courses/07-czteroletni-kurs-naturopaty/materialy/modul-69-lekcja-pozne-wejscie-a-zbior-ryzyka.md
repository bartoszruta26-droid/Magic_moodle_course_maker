# Moduł 69. Późne wejście do obserwacji zmienia mianownik

**Cel:** wyznacz, kto należy do zbioru ryzyka w chwili zdarzenia, gdy badanie zaczyna obserwować część uczestników później.

## Teoria

Czas w analizie może biec od wspólnego początku programu, choć dane poszczególnych osób zbiera się od różnych tygodni. Przy opóźnionym wejściu do obserwacji osoba dołącza do mianownika dopiero od swojego wejścia, nie od początku osi czasu. W tym modelu do obserwacji można wejść tylko przed badanym zdarzeniem. Z kolei zakończenie obserwacji bez zdarzenia usuwa osobę z mianowników późniejszych zdarzeń. Wejście i zakończenie nie są zdarzeniami.

W krzywej Kaplana–Meiera przy pojedynczym zdarzeniu mnożymy dotychczasową wartość przez (n − 1)/n, gdzie n to liczba osób w zbiorze ryzyka tuż przed zdarzeniem. Przykłady nie zawierają zdarzeń równoczesnych z wejściem lub wyjściem.

## Rozwiązany przykład

W fikcyjnym programie obserwuje się czas do pierwszej rezygnacji od początku programu. Początkowo obserwowanych jest 5 osób. W tygodniu 1 jedna rezygnuje. W tygodniu 2 do obserwacji wchodzi kolejnych 5 osób, które nie zrezygnowały do tego czasu. W tygodniu 3 następuje kolejna rezygnacja.

- Przed pierwszym zdarzeniem n = 5, więc czynnik wynosi **4/5**. Osoby późno włączone nie były wtedy w obserwacji.
- Przed drugim zdarzeniem n = 4 + 5 = 9, więc czynnik wynosi **8/9**.

Iloczyn to około **71,1%**. Błędne liczenie wszystkich 10 od początku daje 9/10 × 8/9 = **80%**, bo dodaje do wczesnego mianownika osoby, które mogły pojawić się w danych wyłącznie bez wcześniejszego zdarzenia.

## Zadanie samodzielne

Zmień dane: początkowo obserwujemy 4 osoby; w tygodniu 1 jedna rezygnuje. W tygodniu 2 wchodzą kolejne 4 osoby. W tygodniu 3 u jednej osoby kończy się obserwacja bez rezygnacji, a w tygodniu 4 jedna osoba rezygnuje. Podaj oba mianowniki i wartość krzywej po tygodniu 4. Czy zakończenie obserwacji w tygodniu 3 tworzy osobny spadek?

## Odpowiedź i uzasadnienie

Pierwszy mianownik wynosi **4**, drugi **3 + 4 − 1 = 6**. Wynik to 3/4 × 5/6 = **62,5%**. W tygodniu 3 nie ma osobnego spadku; ta osoba nie jest już liczona w tygodniu 4. Zbiór ryzyka może się powiększyć wraz z wejściem nowych osób, choć krzywa nie skacze wtedy w górę.

## Źródło i zakres

[Badanie metodologiczne o opóźnionym wejściu i zbiorze ryzyka](https://pmc.ncbi.nlm.nih.gov/articles/PMC9190030/) pokazuje, dlaczego nie wolno dopisywać wcześniejszego czasu obserwacji. Liczby są fikcyjne. W rzeczywistym badaniu trzeba jeszcze ocenić, czy późne wejście lub utrata obserwacji zależą od rokowania; sam poprawny mianownik nie usuwa każdego błędu doboru.
