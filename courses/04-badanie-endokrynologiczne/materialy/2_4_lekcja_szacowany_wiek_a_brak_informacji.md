# Lekcja 2.4. Szacowany wiek a brak informacji o dokładności

**Cel:** Rozróżnisz wiek podany w wywiadzie jako przybliżony, wiek zapisany bez informacji o jego dokładności oraz brak samej wartości.

Uzupełnienie [modułu 2.4](../course.md). Relacje i dane poniżej są fikcyjne.

## Teoria

„Około 60 lat” i „60 lat, ale nie wiadomo, skąd pochodzi liczba” nie znaczą tego samego. W pierwszej relacji wiemy, że liczba jest przybliżona. W drugiej nie wiemy, czy jest przybliżona. Trzeci stan to brak wieku. Żadnego z nich nie zapisujemy jako zero.

W HL7 FHIR R5 pole `FamilyMemberHistory.age[x]` oznacza wiek krewnego przy zapisie wywiadu, a nie wiek początku choroby. Jeśli wiek podano, `estimatedAge` może oznaczyć, czy to oszacowanie. Wartość `true` znaczy „szacowany”, `false` znaczy „ustalono, że wartość nie jest oszacowaniem”, a brak pola nie rozstrzyga. Reguła `fhs-2` nie dopuszcza flagi bez podanego wieku.

## Przykład rozwiązany

„Ciotka ma teraz około 60 lat. Nie pamiętam, kiedy zaczęły się objawy.” Notatka zachowuje **około 60 lat** przy wieku obecnym, a początek pozostawia nieznany. Model danych może mieć `ageAge` z wartością 60 lat i `estimatedAge: true`. Nie przenosimy liczby 60 do pola wieku początku objawów.

## Zrób samodzielnie

Przygotuj dla każdej relacji jedno zdanie notatki. Dopisz, czy wpisać wiek i jak potraktować flagę oszacowania.

- A. „Ojciec ma około 54 lat.”
- B. „W kartce zapisano 54 lata. Nie wiem, czy to przybliżenie.”
- C. „Nie znam wieku ojca.”
- D. „Z potwierdzonej daty urodzenia i dnia rozmowy wynika, że ojciec ma ukończone 54 lata.” W tym modelu wybieramy zapis wieku, nie daty urodzenia.

## Odpowiedź i uzasadnienie

| Relacja | Notatka | Wiek i flaga |
|---|---|---|
| A | Wiek ojca około 54 lat, według relacji. | 54, `true`: rozmówca podał przybliżenie. |
| B | W kartce podano 54 lata; nie wiadomo, czy to wartość przybliżona. | 54, flaga pominięta: jej brak nie znaczy `false`. |
| C | Wiek ojca nieznany. | Bez wartości i bez flagi. |
| D | W dniu rozmowy ojciec miał ukończone 54 lata na podstawie potwierdzonych dat. | 54, `false`: w przykładzie ustalono wiek w ukończonych latach. |

To ćwiczenie uczy zachowania niepewności w dokumentacji. Wiek krewnego ani typ zapisu nie rozstrzygają o rozpoznaniu.

**Źródło:** [HL7 FHIR R5: definicje FamilyMemberHistory.age[x], estimatedAge i reguły fhs-2](https://hl7.org/fhir/R5/familymemberhistory-definitions.html#FamilyMemberHistory.estimatedAge).
