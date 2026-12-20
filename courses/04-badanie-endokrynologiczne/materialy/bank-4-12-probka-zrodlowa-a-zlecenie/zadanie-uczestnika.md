# Endokrynologia 4.12. Próbka źródłowa a zlecenie badania

**Cel:** odtworzyć pochodzenie próbki i powiązanie ze zleceniem bez zamiany tych relacji. **Maksimum: 8 pkt.**

## Teoria i przykład rozwiązany

W FHIR R5 pole `Specimen.parent` wskazuje próbkę, z której pochodzi opisywana próbka. Pole `Specimen.request` wskazuje zlecenie, które wymagało pobrania próbki. Pierwsze łączy dwa rekordy próbek, drugie łączy rekord próbki ze zleceniem. Wspólny numer zlecenia nie jest dowodem wspólnego pochodzenia.

Przykład: w fikcyjnej karcie zapisano, że próbka P-21 pochodzi z P-20. Osobno zaznaczono, że pobrania P-21 wymagało zlecenie Z-6. W karcie P-21 wpisujemy P-20 do `parent`, a Z-6 do `request`. Karta P-20 nie wskazuje na tej podstawie P-21 jako swojej próbki źródłowej.

## Zadanie

Karty są fikcyjne. W każdej kolumnie podano tylko potwierdzone informacje. Zapis „brak danych” nie oznacza potwierdzonego braku relacji.

| Karta próbki | Potwierdzona próbka źródłowa | Potwierdzone zlecenie wymagające pobrania |
| --- | --- | --- |
| P-41 | P-40 | Z-9 |
| P-42 | P-40 | brak danych |
| P-43 | brak danych | Z-9 |

1. Uzupełnij `parent` i `request` dla P-41. **(2 pkt)**
2. Uzupełnij te dwa pola dla P-42 i P-43. Jeżeli nie ma podstawy do wpisania odsyłacza, pozostaw pole niewypełnione i nazwij brakującą informację. **(4 pkt)**
3. Czy z zapisów można potwierdzić wspólne pochodzenie P-41 i P-42? A P-41 i P-43? Uzasadnij obie odpowiedzi. **(2 pkt)**

Identyfikatory są skrótami do ćwiczenia, nie gotowymi odsyłaczami FHIR. Zadanie dotyczy dokumentacji, nie pobierania próbek ani interpretacji wyników.
