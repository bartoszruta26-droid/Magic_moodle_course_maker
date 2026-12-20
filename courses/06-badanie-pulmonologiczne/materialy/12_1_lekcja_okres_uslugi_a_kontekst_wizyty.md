# Lekcja 12.1. Okres opisanej usługi a kontekst wizyty

**Cel:** Z fikcyjnej karty dokumentu odróżnisz okres czynności od powiązanej wizyty i daty utworzenia odsyłacza.

Uzupełnienie [modułu 12.1](../course.md) i [lekcji o czasie załącznika](12_1_lekcja_czas_zalacznika_a_czas_odsylacza.md). Są to fikcyjne metadane, bez zapisów pacjentów.

## Teoria

W HL7 FHIR R5 pole **`DocumentReference.period`** opisuje czas świadczenia lub czynności, której dotyczy dokument. **`DocumentReference.context`** odsyła do powiązanej wizyty, terminu lub epizodu opieki. Wizyta może być dłuższa niż jedna opisana w dokumencie czynność. Pole **`DocumentReference.date`** wskazuje moment utworzenia odsyłacza, a nie okres tej czynności. To trzy różne informacje.

## Przykład rozwiązany

Fikcyjna wizyta E1 trwała od 09:00 do 10:00. Opisane w dokumencie warsztatowe ćwiczenie pomiarowe trwało od 09:20 do 09:30. Odsyłacz do dokumentu utworzono o 12:15. **`context` wskazuje E1, `period` wynosi 09:20–09:30, a `date` to 12:15.** Ćwiczenie trwało 10 minut. Nie zajęło całej godziny wizyty ani nie odbyło się o 12:15.

## Zrób samodzielnie

Wszystkie godziny na kartach należą do jednego dnia i tej samej strefy.

| Karta | Powiązanie w `context` | `period` | `date` |
| --- | --- | --- | --- |
| A | Wizyta E2, 14:00–15:00 | 14:10–14:35 | 16:00 |
| B | Wizyta E2, 14:00–15:00 | nie podano | 16:00 |
| C | nie podano | 14:20–14:45 | 16:00 |

1. Ile minut trwała opisana czynność w A? Uzasadnij wybór pól.
2. Czy w B można wstawić 14:00–15:00 jako okres czynności? Co da się ustalić w C?
3. Czy identyczne `date` dowodzi, że wszystkie trzy czynności odbyły się jednocześnie?

## Odpowiedź i uzasadnienie

1. **25 minut**, od 14:10 do 14:35. Korzystamy z okresu usługi, nie z długości wizyty.
2. **Nie.** B dokumentuje powiązanie z wizytą, ale nie czas trwania opisanej czynności. W C okres czynności jest podany i wynosi **25 minut**, jednak karta nie wskazuje wizyty.
3. **Nie.** Godzina 16:00 opisuje utworzenie odsyłaczy. Nie zastępuje okresu czynności ani nie dowodzi, że czynności miały wspólny początek.

Źródło: [HL7 FHIR R5, szczegółowe definicje DocumentReference](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.period).
