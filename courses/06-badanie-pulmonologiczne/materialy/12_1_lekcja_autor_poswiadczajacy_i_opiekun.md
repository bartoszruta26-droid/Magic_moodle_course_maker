# Lekcja 12.1. Autor, poświadczający i opiekun dokumentu to różne role

**Cel:** Z fikcyjnej karty dokumentu poprawnie odczytasz, kto odpowiada za treść, kto ją poświadczył i do kogo zgłosić problem z dostępem do aktualnego dokumentu.

Uzupełnienie [modułu 12.1](../course.md). Przykłady nie zawierają danych pacjentów i nie opisują skutków prawnych podpisu.

## Teoria

W HL7 FHIR R5 rekord `DocumentReference` pozwala rozdzielić trzy role:

- **`author`** wskazuje podmiot odpowiedzialny za dodanie informacji do dokumentu. Nie musi to być osoba, która technicznie wpisała tekst.
- **`attester.party`** wskazuje podmiot, który poświadczył poprawność dokumentu; **`attester.time`** może podawać czas tego poświadczenia. Sama obecność w polu `author` nie oznacza poświadczenia.
- **`custodian`** wskazuje organizację odpowiedzialną za utrzymanie dokumentu i dostęp do niego. Miejsce przechowywania pliku ani dostawca serwera nie muszą wskazywać tej organizacji. Pole nie przyznaje czytelnikowi prawa dostępu.

Brak pola znaczy, że karta nie podaje tej informacji. Nie dowodzi, że dana czynność nie miała miejsca.

## Przykład rozwiązany

Na fikcyjnej karcie opisu badania `author` wskazuje Zespół A, a `attester.party` wskazuje Osobę B z czasem 11:10. `custodian` to Archiwum C, natomiast sam plik znajduje się na serwerze D. Za treść odpowiada **Zespół A**; zapisane poświadczenie pochodzi od **Osoby B**. Jeśli trzeba wyjaśnić, gdzie uzyskać aktualny dokument, wskazanym opiekunem jest **Archiwum C**, nie serwer D. Godzina 11:10 opisuje poświadczenie, nie czas badania.

## Zrób samodzielnie

| Karta | Autor | Poświadczający | Opiekun | Miejsce pliku |
| --- | --- | --- | --- | --- |
| X | Zespół E | nie podano | Archiwum F | serwer G |
| Y | Zespół H | Osoba K, godz. 14:25 | nie podano | serwer L |

1. Co w karcie X można stwierdzić o treści, dostępie i poświadczeniu?
2. Czy na karcie Y serwer L wystarcza do ustalenia opiekuna? Jak opiszesz godzinę 14:25?
3. Które pole trzeba sprawdzić, zanim przypisze się poświadczenie samemu autorowi?

## Odpowiedź i uzasadnienie

1. **Zespół E** figuruje jako autor, a **Archiwum F** jako opiekun. **Nie podano poświadczenia**; nie można stwierdzić, że go nie było.
2. **Nie.** Serwer to miejsce techniczne, nie wskazanie odpowiedzialnej organizacji. **14:25** dotyczy poświadczenia Osoby K, nie badania ani wpisania dokumentu.
3. **`attester.party`**. Ten sam podmiot może występować w obu rolach, ale trzeba to odczytać z karty, nie zakładać na podstawie autorstwa.

Źródło: [HL7 FHIR R5, szczegółowe definicje DocumentReference](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.author).
