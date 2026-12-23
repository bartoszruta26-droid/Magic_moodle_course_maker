# 4.1. Każda suma osobno pasuje, ale czy obie pasują razem?

**Cel:** Sprawdzisz zgodność dwóch zaokrąglonych podsumowań, które muszą korzystać z tego samego odczytu źródłowego.

## Teoria

Gdy podsumowania A+B i B+C korzystają z tego samego źródłowego B, nie wolno podstawić jednej dopuszczalnej wartości B do pierwszej sumy, a innej do drugiej. Najpierw ustal, jakie B dopuszcza pierwszy zapis, potem jakie dopuszcza drugi. Dopiero część wspólna pozwala uznać podsumowania za możliwe razem. W makiecie źródło zapisuje setne, a po dodaniu wyniku program zaokrągla do dziesiątych; przy dokładnej połowie wybiera parzystą cyfrę dziesiątych.

## Rozwiązany przykład

Wiersze A i C pokazują 2,0; B pokazuje 1,0. A i C mogą zatem wynosić od 1,95 do 2,05, a B od 0,95 do 1,05. Pole **A+B = 3,1** oznacza źródłową sumę od 3,06 do 3,14: krańce 3,05 i 3,15 zaokrągliłyby się do wartości z parzystą dziesiątą. Nawet przy największym A = 2,05 potrzeba B co najmniej 1,01. Pole **B+C = 2,9** dopuszcza źródłową sumę od 2,86 do 2,94. Przy najmniejszym C = 1,95 daje to B najwyżej 0,99. Osobno każda suma pasuje do wierszy, ale **nie ma wspólnej wartości B**. Nie wiemy, który wpis jest błędny; należy sprawdzić, czy sumy rzeczywiście dotyczą tych samych odczytów i tej samej reguły.

## Ćwiczenie samodzielne

W nowej fikcyjnej tabeli A i C wyświetlono jako 4,0, B jako 1,0. Program pokazuje **A+B = 5,1** i **B+C = 4,9**. Czy mogą to być sumy tych samych trzech wartości źródłowych? Następnie przyjmij, że drugi zapis po sprawdzeniu wynosi **5,0**. Podaj jedną możliwą trójkę źródłową lub wykaż, że nadal jej nie ma.

## Odpowiedź i uzasadnienie

A oraz C mogą wynosić od 3,95 do 4,05. Pierwszy zapis wymaga sumy co najmniej 5,06, więc B ≥ 1,01. Drugi zapis 4,9 ogranicza sumę do najwyżej 4,94, więc B ≤ 0,99. Nie istnieje wspólne B. Po sprawdzeniu drugiego zapisu na 5,0 trójka **A = 4,05, B = 1,01, C = 3,99** spełnia warunki: wiersze pokazują 4,0; 1,0; 4,0, pierwsza suma 5,06 wyświetla się jako 5,1, druga 5,00 jako 5,0. Zgodność potwierdza możliwość tej trójki, nie to, że była rzeczywistym źródłem.

Źródło reguły zaokrąglania: [NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Wszystkie dane są fikcyjne, bez progów klinicznych.
