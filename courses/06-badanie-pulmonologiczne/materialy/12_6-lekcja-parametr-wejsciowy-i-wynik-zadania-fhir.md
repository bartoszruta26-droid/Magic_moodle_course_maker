# 12.6. Plik do sprawdzenia to nie wynik sprawdzenia

**Cel:** rozdziel dane wejściowe od wyniku zadania w fikcyjnym przekazaniu pracy między dwiema osobami.

## Teoria

W HL7 FHIR R5 `Task.input` opisuje dodatkowe informacje potrzebne do wykonania zadania, a `Task.output` opisuje to, co zadanie wytworzyło. Każdy parametr ma typ informujący, co oznacza, oraz wartość. Ten sam dokument może być wyjściem jednego zadania, a wejściem następnego, ale to nie znaczy, że następne zadanie już go zweryfikowało. Stan zadania i treść jego wyniku to osobne informacje.

## Rozwiązany przykład

W fikcyjnej pracowni szkolnej zadanie A polega na przygotowaniu pustego formularza i zwraca szablon S jako `output`. Zadanie B ma porównać S z instrukcją I, więc oba są jego `input`. Dopiero po wykonaniu porównania B zapisuje protokół P w `output`. Widząc S w wejściu B, można ustalić, nad czym zadanie pracuje, ale nie odczytać wyniku porównania.

## Ćwiczenie samodzielne

Zadanie C dostało dwa fikcyjne materiały: kartę pomiarową K i listę pól L. Po sprawdzeniu powstał raport R: „Na karcie brak pola wersji formularza”. Kolejne zadanie D ma użyć R do przygotowania poprawionej pustej karty, ale jeszcze jej nie zapisano.

1. Przypisz K, L i R do wejścia lub wyjścia zadania C.
2. Przypisz R w zadaniu D. Czy jest już dostępna poprawiona karta?
3. Co zapisałbyś w protokole odbioru, jeśli widzisz jedynie wejście D i nie masz informacji o jego statusie?

## Odpowiedź i uzasadnienie

K i L są wejściami C; R jest jego wyjściem. Ten sam R jest wejściem D. Nie ma podstaw, aby uznać poprawioną kartę za zapisaną. W protokole zapisz: „Raport R przekazano jako materiał wejściowy zadania D; nie potwierdzono poprawionej karty”. Nie oznaczaj karty jako nieistniejącej ani zadania jako zakończonego wyłącznie dlatego, że w widocznym zapisie brakuje wyjścia lub statusu. To przykład przepływu dokumentów, bez danych pacjentów i bez oceny klinicznej.

Źródło: [HL7 FHIR R5, Task.input i Task.output](https://hl7.org/fhir/R5/task-definitions.html#Task.input).
