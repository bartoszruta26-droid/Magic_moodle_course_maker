# 4.1. Taki sam wynik na ekranie: suma czy średnia? (8 pkt)

**Cel:** Rozpoznaj ograniczenie porównania raportów, które nie podają rodzaju działania lub listy użytych odczytów.

## Teoria i przykład

Suma dodaje wybrane wartości, średnia dzieli ich sumę przez liczbę wybranych wartości. Sam pokazany wynik nie ujawnia ani działania, ani tego, które wiersze weszły do rachunku. W makiecie źródła mają po dwa miejsca dziesiętne, a dopiero wynik agregacji zaokrągla się do dziesiątych (remis zaokrągla się do parzystej dziesiątej).

**Przykład:** odczyty 1,20; 1,30; 2,50 mają średnią 5,00/3, na ekranie 1,7. Odrębny raport może podać 2,5 zarówno jako sumę pierwszych dwóch odczytów, jak i sumę samego trzeciego. Zgodność napisu nie potwierdza tego samego zestawu odczytów.

## Zadanie

Karta szkoleniowa podaje trzy fikcyjne odczyty: **A = 1,21**, **B = 2,43**, **C = 3,56**. W raporcie widzisz jedynie pole „Podsumowanie: **2,4**”. Nie podano działania ani listy odczytów. W każdym rozważanym wariancie zastosuj zaokrąglenie dopiero na końcu.

1. Oblicz średnią A+B+C, średnią tylko A i C oraz sumę tylko B. Dla każdej pokaż wartość przed i po zaokrągleniu. **(3 pkt)**
2. Czy na tej podstawie można ustalić operację? Czy znajomość samej liczby wierszy wystarcza, aby potwierdzić, które wiersze policzono? Uzasadnij. **(2 pkt)**
3. Napisz, o co poprosisz osobę, która przygotowała raport. Jeśli potwierdzi średnią z A i C, podaj etykietę podsumowania pokazującą operację, użyte wiersze i wynik. **(3 pkt)**

Źródło reguły zaokrąglenia: [NIST SP 811, dodatek B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors). Dane są dydaktyczne, bez interpretacji zdrowotnej.
