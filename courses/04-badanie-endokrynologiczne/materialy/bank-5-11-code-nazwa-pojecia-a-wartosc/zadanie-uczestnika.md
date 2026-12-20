# Zadanie 5.11. DICOM SR: nazwa pola a zakodowana wartość

**Cel:** w uproszczonej parze nazwa–wartość odróżnisz to, co jest opisywane, od odpowiedzi zakodowanej w elemencie typu CODE. Maksymalnie **8 punktów**.

## Teoria i rozwiązany przykład

W DICOM SR `Concept Name Code Sequence` może opisywać nazwę pary nazwa–wartość albo nagłówek. Dla elementu z `Value Type = CODE` wartość jest zapisana oddzielnie: `Concept Code Sequence` zawiera dokładnie jeden element. W uproszczonym przykładzie nazwa „Czytelność adnotacji?” i wartość „Czytelna” pełnią różne role. Nawet jeśli obie są zakodowane, zamiana miejsc nie daje tej samej informacji.

## Zadanie

Poniższe polskie nazwy są jedynie fikcyjnymi opisami znaczenia kodów. Nie są gotowymi kodami DICOM ani dokumentacją badania.

| Wiersz | Value Type | Nazwa pojęcia | Wartość kodowana |
|---|---|---|---|
| A | CODE | Czy sprawdzono jednostkę? | Tak |
| B | CODE | Czy sprawdzono etykietę? | Tak |
| C | CODE | Tak | Czy sprawdzono jednostkę? |
| D | CODE | Czy sprawdzono etykietę? | brak sekwencji wartości |
| E | CONTAINER | Przegląd danych | nie dotyczy w tej kolumnie |

1. Co mówią A i B i dlaczego ten sam kod wartości nie oznacza identycznej obserwacji? **(2 pkt)**
2. Jak poprawić C, jeśli intencją było odtworzenie pary z A? **(2 pkt)**
3. Czy w D sama nazwa pojęcia wystarcza do kompletnego elementu CODE? Co należy zrobić przed interpretacją? **(2 pkt)**
4. Czy brak zakodowanej odpowiedzi „Tak/Nie” w E oznacza ten sam problem co w D? Uzasadnij. **(2 pkt)**
