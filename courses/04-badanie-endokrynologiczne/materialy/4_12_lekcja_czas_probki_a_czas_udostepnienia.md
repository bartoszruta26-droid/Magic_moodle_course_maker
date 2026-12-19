# Lekcja 4.12: kolejność pobrania a kolejność udostępnienia wyników

**Cel:** ułożysz wyniki na właściwej osi czasu i wyjaśnisz, kiedy brak czasu pobrania uniemożliwia porównanie chronologiczne.

Uzupełnienie [rozdziału 4.12](../course.md). To fikcyjne raporty znacznika X w umownych jednostkach, bez danych pacjentów i bez interpretacji zdrowotnej.

## Teoria

Godzina pobrania mówi, kiedy uzyskano materiał. Godzina udostępnienia wyniku mówi, kiedy dana wersja wyniku stała się dostępna. Próbka wcześniejsza może mieć wynik później niż próbka pobrana później. Oś pobrań odpowiada na pytanie o kolejność obserwacji, a oś udostępniania na pytanie, kiedy wynik można było przeczytać. Jeśli brakuje pierwszego czasu, nie wstawiamy automatycznie drugiego w jego miejsce.

[HL7 FHIR R5: Observation](https://hl7.org/fhir/R5/observation-definitions.html) rozdziela czas, do którego odnosi się obserwacja (`effective[x]`), i czas udostępnienia jej wersji (`issued`). W tym ćwiczeniu czas obserwacji jest chwilą pobrania próbki punktowej. W innych zapisach może oznaczać przedział i wtedy trzeba zachować obie granice.

## Przykład rozwiązany

Próbka P pobrana o 08:00 ma wartość 12 i została udostępniona o 13:30. Próbka R pobrana o 10:00 ma wartość 9 i została udostępniona o 11:00. Według pobrań kolejność to **P → R**, więc w tych dwóch rekordach wartość przechodzi z 12 do 9 (−3). Według udostępnienia kolejność to **R → P**. Te dwa porządki odpowiadają na różne pytania. Sortowanie po udostępnieniu daje pozorną zmianę 9 → 12.

## Zrób samodzielnie

Wszystkie wpisy pochodzą z jednego umownego dnia i tej samej strefy czasowej. Wartości A, B i C są w tej samej jednostce.

| Próbka | Pobranie | Udostępnienie | Wartość X |
| --- | --- | --- | ---: |
| A | 07:45 | 12:10 | 18 |
| B | 09:00 | 10:15 | 14 |
| C | 10:30 | 13:00 | 16 |
| D | brak informacji | 11:00 | 20 |

1. Ułóż A, B i C według pobrania, podaj dwie kolejne różnice oraz zmianę od pierwszej do ostatniej próbki.
2. Ułóż wszystkie cztery wpisy według udostępnienia. Który wynik stał się dostępny pierwszy?
3. Czy można wstawić D na godzinę 11:00 w osi pobrań? Zapisz krótko ograniczenie.

## Odpowiedź i uzasadnienie

1. A → B → C: 18 → 14 → 16, czyli kolejno −4 i +2, od pierwszej do ostatniej −2. To opis tych trzech wpisów, nie wniosek o utrzymującym się trendzie.
2. B → D → A → C. Pierwszy udostępniono B, choć w porządku znanych pobrań wcześniej była A.
3. Nie. 11:00 oznacza udostępnienie, nie pobranie. D pozostaje wynikiem z nieustaloną pozycją na osi pobrań do czasu wyjaśnienia. Jeżeli chronologia ma znaczenie dla realnej oceny, wykwalifikowana osoba powinna oprzeć się na pełnym raporcie i potwierdzonych czasach.
