# 4.1. Dane do ustawienia skali a dane do jej sprawdzenia

**Cel:** odróżnić punkty użyte do zbudowania przelicznika od niezależnej kontroli, która może ujawnić rozbieżność poza tymi punktami.

## Teoria

Punkty kalibracyjne wiążą odczyt sygnału z wartościami odniesienia. Jeżeli z tych samych punktów ustalimy wzór, a potem sprawdzimy, że wzór przez nie przechodzi, potwierdzamy dopasowanie, nie niezależne sprawdzenie. Kontrolę czytamy osobno: jej wartości nie użyto do ustalenia tego przelicznika. Jeżeli kontrola różni się od oczekiwania, sposób rozstrzygnięcia zależy od wcześniej ustalonych kryteriów i procedury, nie od dopisywania progu po fakcie.

## Rozwiązany przykład

Papierowa karta A mówi: wartość 0 daje sygnał 0, wartość 10 daje sygnał 20. Fikcyjna instrukcja szkoleniowa przyjmuje więc przelicznik „sygnał ÷ 2”. Ponowne wyliczenie 20 ÷ 2 = 10 tylko odtwarza punkt użyty w budowie skali. Niezależna karta kontrolna ma przypisaną wartość 5, ale jej sygnał to 12. Przelicznik dał **6**, czyli **+1** względem wartości przypisanej. To sygnał do wyjaśnienia, nie automatyczna decyzja o wszystkich wynikach.

## Zrób samodzielnie

W drugim modelu ustalono „sygnał ÷ 4” z kart P i Q. Wszystkie liczby są fikcyjne i w jednostkach umownych.

| Karta | Rola w ćwiczeniu | Wartość przypisana | Sygnał |
| --- | --- | ---: | ---: |
| P | punkt użyty do wzoru | 0 | 0 |
| Q | punkt użyty do wzoru | 8 | 32 |
| R | odrębna kontrola | 4 | 20 |
| S | odrębna kontrola | 6 | 24 |

1. Przelicz sygnały Q, R i S. W których kartach wynik zgadza się z wartością przypisaną?
2. Która rozbieżność jest niezależną informacją o działaniu przelicznika? Czy zgodność Q i S pozwala ją pominąć?
3. Zapisz krótki wniosek, uwzględniając, że nie podano kryterium akceptacji.

## Odpowiedź i uzasadnienie

1. **Q: 8**, zgodny, ale użyty do budowy wzoru. **R: 5**, czyli +1 względem 4. **S: 6**, zgodny jako odrębna kontrola.
2. **R** ujawnia różnicę w punkcie, którego nie użyto do dopasowania. Zgodność Q i S jej nie usuwa; każdy z tych zapisów odpowiada na inne pytanie.
3. „Kontrola R odbiega o +1, S jest zgodna. Brak podanego kryterium akceptacji; nie można zaklasyfikować serii na tej podstawie”. Nie zmieniamy skali ani progu po zobaczeniu wyniku.

To model do nauki czytania dokumentacji, nie procedura kalibracji, walidacji laboratorium ani interpretowania próbek pacjentów.

[Rozdział 4.1](../4_1_wprowadzenie_do_diagnostyki_laboratoryjnej.md) · [ICH M10 (FDA): odrębne role wzorców kalibracyjnych i próbek kontroli jakości](https://www.fda.gov/media/162903/download).
