# 12.6. Stan zadania a jego wytwór

**Cel:** w fikcyjnych wpisach odróżnisz informację o stanie zadania od informacji o tym, co zadanie wytworzyło.

## Teoria

W HL7 FHIR R5 pole `Task.status` opisuje stan zadania, a `Task.output` zawiera jego zapisane wyniki, np. odnośnik do dokumentu. Każda pozycja wyniku ma typ mówiący, czym jest, oraz wartość. Lista wyników może być pusta w bazowym standardzie, ale lokalny proces może wymagać konkretnego wyniku przed przekazaniem pracy dalej. Samo `completed` nie identyfikuje dokumentu. Z kolei sam zapisany plik nie dowodzi, że zadanie jest zakończone.

## Przykład rozwiązany

Fikcyjny zespół szkoleniowy przygotowuje podsumowanie ćwiczenia oddechowego. Jego lokalna zasada wymaga **stanu zakończonego i odnośnika oznaczonego jako podsumowanie**. Wpis `completed` zawiera jedynie wynik typu „notatka techniczna”, z odnośnikiem do pliku N-01. Zadanie oznaczono jako zakończone, ale wymagane podsumowanie nie jest wskazane. N-01 nie staje się podsumowaniem dlatego, że jest jedynym plikiem.

## Ćwiczenie samodzielne

Zastosuj powyższą fikcyjną zasadę. Odnośniki w tabeli są szkolnymi identyfikatorami, nie danymi pacjentów.

| Wpis | Stan zadania | Zapisane wyniki |
| --- | --- | --- |
| A | `completed` | „Podsumowanie” → P-11 |
| B | `in-progress` | „Podsumowanie” → P-12 |
| C | `completed` | Brak |
| D | `completed` | „Notatka techniczna” → N-14; „Podsumowanie” → P-14 |

Dla każdego wiersza odpowiedz, czy **oba warunki** są widoczne w zapisie. Gdy są spełnione, wskaż identyfikator podsumowania. Gdy nie są, powiedz, którego warunku brakuje.

## Odpowiedź i uzasadnienie

- **A:** tak, właściwym odnośnikiem jest **P-11**.
- **B:** nie, odnośnik jest, ale zapis nadal oznacza zadanie w toku. Sam odnośnik nie zmienia stanu.
- **C:** nie, zadanie oznaczono jako zakończone, lecz nie wskazano podsumowania. Nie oznacza to automatycznie, że dokument nigdzie nie istnieje.
- **D:** tak, właściwym odnośnikiem jest **P-14**. Identyfikujemy wynik po jego typie, nie po kolejności na liście.

W tej próbie oceniasz wyłącznie zawartość wpisu. Do stwierdzenia, że odbiorca może otworzyć podsumowanie i że jest ono właściwe, potrzebny jest odrębny odczyt. Zasada z ćwiczenia nie jest uniwersalnym wymogiem FHIR ani wskazówką dotyczącą leczenia.

- [Program kursu: moduł 12.6](../course.md)
- [HL7 FHIR R5: `Task.status` i `Task.output`](https://hl7.org/fhir/R5/task-definitions.html#Task.output)
