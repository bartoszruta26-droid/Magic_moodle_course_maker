# 3.10. Składowa wyniku czy odsyłacz do osobnego rekordu?

**Cel:** W fikcyjnym formularzu wskażesz, które wartości są zapisane bezpośrednio w rekordzie, a które wymagają odczytania osobnej obserwacji.

## Teoria

W HL7 FHIR składowa `Observation.component` jest częścią odczytanego rekordu; jej kod i wartość można odczytać z tego rekordu. Pole `Observation.hasMember` może wskazywać osobny zasób należący do grupy. Jeśli odsyłacz wskazuje inną obserwację, jej wartość lub powód braku ustala się z tamtego zasobu, a nie z samego odsyłacza. Niedostępny zasób członkowski nie jest tym samym co odczytany zasób, w którym jawnie zapisano brak danego wyniku.

## Przykład rozwiązany

Fikcyjny rekord grupy ma składową `CZAS-A` o wartości 8 jednostek umownych i odsyłacz `hasMember` do `Observation/proba-b`. Odczyt osobnego rekordu potwierdza w nim wartość 12. Do notatki wpisujemy „8 ze składowej grupy, 12 z osobnej obserwacji proba-b”. Nie dopisujemy 12 jako głównej wartości grupy ani nie sumujemy liczb bez zadanej reguły.

## Ćwiczenie samodzielne

W szkolnym wyciągu grupa zawiera składową `WSK-A` z wartością 0 j.u. i dwa odsyłacze: `Observation/proba-c` oraz `Observation/proba-d`. C odczytano: ma kod `WSK-C`, brak wartości i jawny `dataAbsentReason`. D jest dla odbiorcy niedostępna. Wszystkie kody są fikcyjne. Napisz trzy krótkie wiersze raportu. Czy można użyć trzech zer lub odnotować brak pomiaru dla D?

## Odpowiedź i uzasadnienie

- **A:** „0 j.u., odczytane ze składowej WSK-A”. Zero to tutaj rzeczywista zapisana liczba.
- **C:** „Odczytano osobną obserwację WSK-C; bez wartości, z raportowanym powodem braku”. Nie zastępuj powodu zerem.
- **D:** „Istnieje odsyłacz do proba-d; wynik nieustalony dla odbiorcy”. Bez dostępu nie wiadomo, czy osobny rekord zawiera wartość, odnotowany brak lub inne dane.

Źródło: [HL7 FHIR R5: definicje Observation.hasMember i Observation.component](https://hl7.org/fhir/R5/observation-definitions.html#Observation.hasMember). To ćwiczenie o dokumentacji, nie interpretacja wyniku klinicznego.
