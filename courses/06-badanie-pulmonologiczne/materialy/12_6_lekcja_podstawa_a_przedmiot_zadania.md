# Lekcja 12.6. Podstawa zadania a przedmiot jego wykonania

**Cel:** W fikcyjnym przebiegu przekazania zadania wskażesz, który dokument je uzasadnia, a który należy wykonać lub zmienić.

Uzupełnienie [modułu 12.6](../course.md). Używamy skrótowych identyfikatorów i nie przesyłamy dokumentacji pacjentów.

## Teoria

W HL7 FHIR R5 pole `Task.basedOn` odsyła do nadrzędnej podstawy zlecenia zadania. `Task.focus` wskazuje bezpośredni przedmiot pracy: na przykład polecenie do wykonania albo zasób, który zadanie ma zmienić. Są to odrębne role. Jeżeli istnieje tylko jedno zlecenie do wykonania i nie wskazano osobnej podstawy nadrzędnej, nie kopiujemy odsyłacza z `focus` do `basedOn`. Żaden z odsyłaczy sam nie oznacza, że zadanie przyjęto lub wykonano.

## Przykład rozwiązany

Plan organizacyjny `CarePlan/P1` przewiduje telefoniczne przekazanie instrukcji do wcześniej ustalonej wizyty. Powstało osobne polecenie `ServiceRequest/S1`, które zespół ma wykonać. W zapisie zadania `basedOn` wskazuje **P1**, bo to podstawa nadrzędna; `focus` wskazuje **S1**, bo to polecenie jest wykonywane. Brak wiadomości zwrotnej nie jest potwierdzeniem wykonania.

## Zrób samodzielnie

1. Task A ma wykonać zgłoszenie `ServiceRequest/S2`. Nie podano innego dokumentu uzasadniającego zadanie. Gdzie zapisać S2 i co zrobić z drugim polem?
2. Task B powstał na podstawie `CarePlan/P2` i ma zmienić rezerwację `Appointment/W1`. Zapisz oba odsyłacze.
3. W Task C ktoś wpisał `ServiceRequest/S3` do obu pól. Wiadomo tylko, że należy wykonać S3. Popraw zapis. Czy z poprawionego zapisu wolno wywnioskować, że zadanie się zakończyło?

## Odpowiedź i uzasadnienie

1. **`focus → ServiceRequest/S2`**, bez `basedOn`: nie udokumentowano osobnej podstawy.
2. **`basedOn → CarePlan/P2`**, **`focus → Appointment/W1`**. Plan określa, dlaczego zadanie powstało, a rezerwacja to zasób, który trzeba zmienić.
3. Pozostaw **`focus → ServiceRequest/S3`**, usuń zdublowany `basedOn`. O zakończeniu nie rozstrzyga odsyłacz, tylko odrębna informacja o stanie i, gdy potrzebne, udokumentowany rezultat.

**Źródło:** [HL7 FHIR R5: definicje Task.basedOn i Task.focus](https://hl7.org/fhir/R5/task-definitions.html#Task.basedOn).
