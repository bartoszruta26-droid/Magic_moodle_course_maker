# Ocenianie w Moodle — zaokrąglona etykieta a granica zaliczenia

**Ćwiczenie z fikcyjną rubryką punktową.** Reguły służą do obliczeń w tej karcie, nie opisują domyślnej konfiguracji Moodle.

W szkoleniowym archiwum pozostał jedynie wynik wyświetlany **17,50 pkt**. W tym przykładzie wynik źródłowy jest zapisany z dokładnością do 0,001 pkt, a do wyświetlenia zaokrągla się go do 0,01 pkt, z połową w górę. Reguła zaliczenia porównuje z progiem **wartość źródłową**, nie wyświetlaną.

## Zadanie

1. Podaj najmniejszą i największą możliwą wartość źródłową. Czy **17,505 pkt** nadal mogłoby dać etykietę 17,50?
2. Dla każdej z trzech reguł ustal, czy na podstawie samej etykiety można rozstrzygnąć zaliczenie: co najmniej 17,495 pkt; co najmniej 17,500 pkt; co najmniej 17,505 pkt.
3. Dwa dodatkowe warianty różnią się jednym słowem: „co najmniej 17,504 pkt” i „powyżej 17,504 pkt”. Rozstrzygnij oba.

## Klucz

Dziesięć możliwych wartości to **17,495–17,504 pkt** co 0,001 pkt. **17,505** wyświetliłoby się jako **17,51**.

| Reguła źródłowa | Ile z 10 możliwych wartości spełnia próg | Wniosek z etykiety |
|---|---:|---|
| Co najmniej 17,495 | 10 | Na pewno zalicza |
| Co najmniej 17,500 | 5 | Nie da się rozstrzygnąć |
| Co najmniej 17,505 | 0 | Na pewno nie zalicza |
| Co najmniej 17,504 | 1 | Nie da się rozstrzygnąć |
| Powyżej 17,504 | 0 | Na pewno nie zalicza |

Liczby w tabeli opisują **możliwe wartości**, a nie prawdopodobieństwo ich wystąpienia. Etykieta może wystarczyć do rozstrzygnięcia tylko wtedy, gdy wszystkie możliwe wartości dają tę samą decyzję według podanej reguły.

**Ocena odpowiedzi:** uzasadnij rozstrzygnięcia skrajnymi dopuszczalnymi wartościami i wskaż, dlaczego równość 17,504 ma inne znaczenie przy dwóch ostatnich regułach.
