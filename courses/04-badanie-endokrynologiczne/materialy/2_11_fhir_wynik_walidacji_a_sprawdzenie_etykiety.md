# 2.11. Kod dozwolony, ale czy sprawdzono jego etykietę?

**Cel:** Na podstawie żądania i odpowiedzi walidatora odróżnisz sprawdzenie kodu od sprawdzenia tekstu pokazywanego człowiekowi.

## Teoria

W FHIR R5 operacja ValueSet `$validate-code` sprawdza dostarczone dane względem zbioru kodów. `display` w żądaniu to etykieta, którą przekazano do sprawdzenia. Jeżeli jej nie wysłano, walidator nie mógł jej sprawdzić, nawet gdy zwrócił `result=true` i zaproponował etykietę we własnym polu `display`. Pole `displayLanguage` określa język sprawdzenia etykiety, jeżeli etykietę podano. Sam status HTTP 200 informuje, że zwrócono odpowiedź; wynik oceny jest w `result`, a szczegóły mogą być w `message` lub `issues`.

## Przykład rozwiązany

W fikcyjnym formularzu wywiadu kod `D1` oznacza „Do omówienia”. Pierwsze żądanie zawiera system i kod, bez etykiety. Walidator zwraca `result=true` oraz `display="Do omówienia"`. Wniosek: kod przeszedł sprawdzenie, a tekst jest propozycją walidatora, nie potwierdzeniem tego, co wcześniej wyświetlił formularz. Drugie żądanie zawiera ten sam system i kod oraz błędną etykietę „Omówiono”. Symulator odpowiada HTTP 200, `result=false` i komunikatem o niezgodnej etykiecie. Nie zapisuj „kodu nie ma w zbiorze”: komunikat wskazuje problem z tekstem, a pierwsze żądanie potwierdziło kod dla tego samego zestawu reguł.

## Ćwiczenie samodzielne

Użyj poniższych trzech odpowiedzi szkolnego walidatora. Wszystkie dotyczą tego samego fikcyjnego systemu, kodu `K2` i tej samej wersji zbioru. Każda ma status HTTP 200.

| Próba | Etykieta wysłana w żądaniu | Odpowiedź |
| --- | --- | --- |
| A | Nie wysłano | `result=true`, proponowane `display="Uzupełniono"` |
| B | „Do uzupełnienia” | `result=false`, komunikat: niezgodna etykieta |
| C | „Uzupełniono” | `result=true`, bez ostrzeżeń |

Zapisz po jednym wniosku dla każdej próby. Która potwierdza zgodność **przesłanej** etykiety? Czy którakolwiek dowodzi, jaki napis widział rozmówca?

## Odpowiedź i uzasadnienie

- **A:** Kod potwierdzony dla podanych reguł. Etykiety wejściowej nie sprawdzono; zwrócony tekst to propozycja.
- **B:** Walidacja przesłanych danych nie przeszła z powodu etykiety. Status HTTP 200 tego nie zmienia, a komunikat nie oznacza odrzucenia samego kodu.
- **C:** Kod i przesłana etykieta przeszły walidację w ćwiczeniu. Żadna próba nie dowodzi, co pokazano w interfejsie podczas rozmowy. Do takiego wniosku potrzebny byłby osobny dowód dotyczący użytego formularza.

Źródło: [HL7 FHIR R5, ValueSet $validate-code: parametry i przykład odpowiedzi](https://hl7.org/fhir/R5/valueset-operation-validate-code.html). Dane i odpowiedzi walidatora są fikcyjne. W tym ćwiczeniu nie wykonuje się operacji na dokumentacji medycznej.
