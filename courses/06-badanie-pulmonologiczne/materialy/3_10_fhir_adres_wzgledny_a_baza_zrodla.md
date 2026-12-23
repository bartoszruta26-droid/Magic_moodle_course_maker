# 3.10 — Ten sam identyfikator w dwóch źródłach danych

**Cel:** rozwinąć względne odwołanie do obserwacji w dokumentacji badania przedmiotowego, zachowując właściwe źródło, i rozpoznać, kiedy powiązania nie da się ustalić. Czas: 10 minut.

## Teoria
FHIR R5 pozwala wskazywać zasoby m.in. pełnym adresem lub adresem względnym. Jeśli odwołanie `Observation/o7` jest względne w zwykłym kontekście REST, jego znaczenie zależy od bazowego adresu usługi. Przy przetwarzaniu zasobu w Bundle może być istotny kontekst wynikający z `entry.fullUrl`; nie wolno po prostu przyjąć dowolnego serwera. Jednakowe lokalne identyfikatory w dwóch systemach nie potwierdzają tożsamości obserwacji. Rozpoznanie właściwego adresu jest inną czynnością niż potwierdzenie odczytu jego treści.

## Rozwiązany przykład
Fikcyjne archiwum A ma bazę `https://a.example/fhir/`, archiwum B — `https://b.example/fhir/`. Karta dokumentacji A wskazuje względnie `Observation/o7`. W kontekście A oznacza to `https://a.example/fhir/Observation/o7`. Karta z B zawierająca ten sam względny tekst wskazuje na `https://b.example/fhir/Observation/o7`. Adresy są różne. Nie można uznać rekordów za jeden ani przypisać treści z B do karty A. W ćwiczeniu nie wykonujemy żadnych połączeń.

## Zadanie samodzielne
Rozpatrz cztery fikcyjne karty dokumentacji. Każdy podany kontekst jest potwierdzonym adresem bazy usługi, poza D.

| Karta | Kontekst | Odwołanie |
|---|---|---|
| A | `https://a.example/fhir/` | `Observation/o9` |
| B | `https://b.example/fhir/` | `Observation/o9` |
| C | `https://b.example/fhir/` | `https://a.example/fhir/Observation/o9` |
| D | brak informacji o bazie | `Observation/o9` |

1. Rozwiń adresy A, B i C.
2. Które karty wskazują ten sam adres? Czy na tej podstawie potwierdzono treść lub wersję rezultatu?
3. Co można zapisać w raporcie o D? Jakiej informacji brakuje?

## Odpowiedź i uzasadnienie
- A i C wskazują `https://a.example/fhir/Observation/o9`, ponieważ pełnego adresu C nie zastępuje baza B.
- B wskazuje `https://b.example/fhir/Observation/o9`. Identyczny fragment `Observation/o9` nie zapewnia zgodności źródeł.
- A i C mają ten sam adres, lecz nie mamy odczytu zasobu ani wersji. Nie potwierdzono też zgodności treści.
- D ma zapisany adres względny, ale nieustalonego adresata. Należy odszukać potwierdzoną bazę źródła lub właściwy kontekst Bundle, jeśli karta pochodziła z Bundle. Nie wybierać A ani B na podstawie przypadkowego podobieństwa.

Praktyczny nawyk: przy przepisywaniu informacji z dokumentacji zachowuj identyfikator wraz z kontekstem jego źródła i zaznaczaj osobno fakt przeczytania konkretnego rezultatu. Powyższe adresy są fikcyjne, nie ma danych pacjenta ani wniosków klinicznych.

Źródło: [HL7 FHIR R5 — References, Literal References](https://hl7.org/fhir/R5/references.html), sprawdzono 23.12.2026.
