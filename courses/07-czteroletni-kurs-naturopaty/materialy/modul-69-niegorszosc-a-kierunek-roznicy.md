# Moduł 69. Niegorszość zależy od tego, która strona oznacza pogorszenie

**Cel:** sprawdzić, czy przedział różnicy wyklucza z góry określone pogorszenie, także wtedy, gdy lepszy wynik to mniejsza liczba.

## Teoria
Niegorszość i równoważność odpowiadają na różne pytania. Niegorszość ma wykluczyć istotną stratę względem porównania, w jedną stronę. Równoważność wymaga, aby obie granice przedziału mieściły się między wcześniej ustalonymi marginesami. Zanim spojrzysz na liczby, zapisz kolejność odejmowania, pożądaną stronę wyniku i margines. Nie wyznaczaj go po obejrzeniu danych.

## Przykład rozwiązany
W fikcyjnej ocenie dwóch instrukcji do ćwiczenia liczymy błędy: mniej znaczy lepiej. Różnicę zapisano jako nowa instrukcja minus dotychczasowa, więc pogorszenie ma znak dodatni. Plan wymaga, by górna granica odpowiednio dobranego przedziału była poniżej +2 błędów. Otrzymano przedział od −4 do +1. Niegorszość według tej reguły wykazano, bo +1 < +2. Nie wykazano równoważności przy granicach −2 i +2, bo −4 nie mieści się między nimi; nie wykazano też przewagi, bo przedział obejmuje zero.

## Zadanie
Drugi raport odejmuje odwrotnie: dotychczasowa minus nowa instrukcja. Przedział wynosi od −1,5 do +3,5 błędu. Założenie pozostaje takie samo: chcemy wykluczyć pogorszenie o co najmniej 2 błędy. Którą granicę porównasz? A co, jeżeli dolna granica wyniesie dokładnie −2?

## Odpowiedź i uzasadnienie
Przy odwróconym odejmowaniu to ujemna strona oznacza pogorszenie nowej instrukcji. Porównuję dolną granicę: −1,5 > −2, więc przy ustalonej regule wykazano niegorszość. Jeśli dolna granica wynosi −2, nie wykluczono różnicy tak dużej jak margines. Uwzględnij przy tym wartości niezaokrąglone oraz plan analizy; sama liczba nie przesądza, czy porównanie było dobrze zaprojektowane.

To dane fikcyjne o czytelności instrukcji, nie ocena skuteczności ćwiczeń ani porada zdrowotna. [ICH E9, §3.3.2](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-e-9-statistical-principles-clinical-trials-step-5_en.pdf), [EMA: dobór marginesu niegorszości](https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-choice-non-inferiority-margin_en.pdf).
