# 4.12. Typ A i typ B: sposób oceny niepewności, nie nazwa błędu

**Cel:** rozpoznasz sposób oceny składowej niepewności w fikcyjnym raporcie i odróżnisz go od wartości korekty.

## Teoria

Ocena **typu A** wykorzystuje analizę statystyczną wartości zmierzonych w określonych warunkach. Ocena **typu B** wykorzystuje inny sposób, np. informację z certyfikatu wzorcowania albo uzasadniony zakres ze specyfikacji. Litera A lub B opisuje sposób uzyskania oceny danej składowej, a nie przesądza, czy błąd jest „losowy” albo „systematyczny”. Sama korekta wskazania również nie jest składową niepewności: przesuwa wynik, a niepewność informuje o jego ograniczeniach.

Źródła: [JCGM VIM 2.28: ocena typu A](https://jcgm.bipm.org/vim/en/2.28.html) i [2.29: ocena typu B](https://jcgm.bipm.org/vim/en/2.29.html).

## Rozwiązany przykład

W fikcyjnym laboratorium składową 0,7 jednostki oszacowano z serii powtórzeń i analizy ich rozrzutu. To ocena typu A. Składową 0,4 jednostki przyjęto z certyfikatu, bez wyznaczania jej z tej serii. To ocena typu B w tym raporcie. Certyfikat podaje też korektę +2 jednostki. Dodanie jej do wskazania 51 daje 53 jednostki, ale +2 nie jest niepewnością standardową.

## Zadanie samodzielne

W innym fikcyjnym raporcie trzy wiersze brzmią:

1. „Składowa 0,6 jednostki obliczona z powtórzonych odczytów próbki kontrolnej”.
2. „Składowa 0,6 jednostki przyjęta z dokumentu odniesienia bez analizy serii w tym laboratorium”.
3. „Korekta −1 jednostka do wskazania 40”.

Przypisz dwa pierwsze wiersze do typu A lub B, oblicz skorygowane wskazanie i wyjaśnij, dlaczego równe liczby w pierwszych dwóch wierszach nie oznaczają takiego samego pochodzenia danych.

## Odpowiedź i uzasadnienie

Pierwsza składowa ma ocenę typu A, druga typu B. Obie mają wartość 0,6, ale jedna pochodzi z analizy pomiarów, druga z dokumentu. W trzecim wierszu skorygowane wskazanie wynosi 39; −1 to korekta, nie ocena składowej niepewności. Nie obliczaj z tych informacji niepewności łącznej bez modelu i informacji o zależnościach składników.

Liczby są fikcyjne. Karta ćwiczy czytanie dokumentacji pomiarowej, nie wnioskowanie kliniczne.
