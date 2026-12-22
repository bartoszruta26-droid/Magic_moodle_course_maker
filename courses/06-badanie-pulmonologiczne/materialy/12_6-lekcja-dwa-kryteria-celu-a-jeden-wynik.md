# 12.6. Dwa kryteria w jednym celu: jeden wynik nie wystarcza

**Cel:** w fikcyjnej karcie opieki oddziel miarę, oczekiwaną wartość i termin od zapisu wyniku, a potem oceń kompletność dowodów.

## Teoria

W HL7 FHIR R5 `Goal.target` opisuje warunki, które mają zostać spełnione. `measure` mówi, co sprawdzamy, `detail[x]` określa oczekiwany poziom lub warunek, a `due[x]` oznacza oczekiwany termin, jeżeli jest wskazany. Termin nie jest datą wykonanego pomiaru. `Goal.outcome` odnosi się do wyniku przy ocenie celu. Gdy w jednym celu zapisano kilka kryteriów, FHIR R5 przyjmuje, że wszystkie muszą być spełnione, aby osiągnąć cały cel. Brak zapisu wyniku nie jest automatycznie porażką ani potwierdzeniem.

## Rozwiązany przykład

W szkolnej symulacji celem zespołu jest przygotowanie czterech czytelnych kart i przegląd dwóch z nich do końca piątku. W piątek zapisano cztery gotowe karty, lecz nie znaleziono protokołu przeglądu. Liczba kart, cel cztery i termin są czym innym niż liczba kart przeglądniętych. Można potwierdzić pierwsze kryterium, ale nie pełne osiągnięcie celu. Nie wolno wpisać, że przegląd wykonało zero osób.

## Zadanie

Zespół ćwiczy obieg fikcyjnych notatek do kursu. Jeden cel ma dwa kryteria: do końca środy ma być ukończonych pięć kart i co najmniej trzy mają mieć udokumentowany przegląd. W środę wieczorem zapisano pięć kart i dwa przeglądy. W czwartek wraz z datą wykonania zapisano trzeci przegląd przeprowadzony w czwartek.

1. Wskaż dwie miary, oczekiwane wartości i termin.
2. Co jest wynikiem obu kryteriów przy ocenie w środę?
3. Czy trzeci przegląd w czwartek oznacza spełnienie celu w środę? Sformułuj jednozdaniowy zapis.

## Odpowiedź i uzasadnienie

1. Miary: liczba ukończonych kart oraz liczba kart z przeglądem. Oczekiwane wartości: pięć i co najmniej trzy; termin: koniec środy.
2. Pierwsze kryterium osiągnięto (5/5); drugiego w środę nie osiągnięto (2 wobec co najmniej 3, przy założeniu kompletnego środowego zestawienia).
3. Nie. „Do końca środy ukończono pięć kart i udokumentowano dwa przeglądy; trzeci wykonano w czwartek.” Ten zapis zachowuje zarówno rezultat, jak i termin, bez cofania znacznika czasu.

Źródło: [HL7 FHIR R5: Goal, definicje target i outcome](https://hl7.org/fhir/R5/goal-definitions.html#Goal.target). Przykłady uczą dokumentacji, nie ustalania celów klinicznych.
