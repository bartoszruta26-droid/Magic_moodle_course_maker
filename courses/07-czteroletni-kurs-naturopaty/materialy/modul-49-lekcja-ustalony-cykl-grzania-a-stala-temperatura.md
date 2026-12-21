# Moduł 49. Powtarzalny cykl grzania: stały rytm to nie stała temperatura

**Cel:** obliczyć najniższą i najwyższą temperaturę w ustalonym cyklu krótkich impulsów grzania.

## Teoria

W prostym modelu mierzymy nadwyżkę temperatury ponad stałe otoczenie. Krótki impuls podnosi ją o A stopni, a do następnego impulsu zostaje ułamek b nadwyżki po ogrzaniu. Gdy na początku cyklu nadwyżka wynosi x, po impulsie jest x + A, a po przerwie b(x + A).

Po wielu cyklach wartości na początku kolejnych cykli mogą się zbliżyć do tej samej liczby. Nie oznacza to, że temperatura przestaje się zmieniać w trakcie cyklu. Dla 0 < b < 1 stały początek x spełnia równanie x = b(x + A), czyli x = bA/(1 − b). Szczyt cyklu to x + A. To model fikcyjnego przedmiotu, nie ogrzewania organizmu.

## Rozwiązany przykład

W otoczeniu o temperaturze 20°C impuls dodaje 4°C, a w przerwie pozostaje połowa nadwyżki (b = 0,5). Od zimnego początku po pierwszym impulsie jest 24°C, a po przerwie 22°C. W ustalonym cyklu x = 0,5 × 4/(1 − 0,5) = 4°C ponad otoczenie. Cykl powtarza się od 24°C do 28°C i z powrotem do 24°C.

## Zadanie samodzielne

Otoczenie ma 20°C, impuls podnosi temperaturę o 3°C, a po przerwie zostaje 75% nadwyżki. Jaka jest temperatura bezpośrednio przed impulsem i po nim w ustalonym cyklu? Sprawdź równanie, wykonując jeszcze jedną przerwę.

## Odpowiedź i uzasadnienie

x = 0,75 × 3/(1 − 0,75) = 9°C ponad otoczenie. Przed impulsem jest 29°C, a po nim 32°C. W przerwie z 12°C nadwyżki zostaje 9°C, czyli znowu 29°C. Odczyt robiony zawsze tylko przed impulsem nie pokazuje szczytu cyklu.
