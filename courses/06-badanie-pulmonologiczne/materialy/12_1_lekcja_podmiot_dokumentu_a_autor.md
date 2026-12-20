# 12.1. Kogo dotyczy dokument, a kto dodał informacje?

**Cel:** w uproszczonym rekordzie FHIR R5 odróżnić podmiot dokumentu od jego autorów i nie uzupełniać brakującego podmiotu na podstawie listy autorów.

## Teoria

`DocumentReference.subject` mówi, **kogo lub czego dotyczy dokument**. Może wskazywać nie tylko pacjenta, lecz także urządzenie lub grupę. Ma krotność 0..1. Pole `DocumentReference.author` wskazuje osoby lub inne podmioty odpowiedzialne za dodanie informacji do dokumentu. To lista 0..*, więc może mieć więcej niż jedną pozycję. Ten sam typ obiektu, np. urządzenie lub osoba, może odgrywać różne role w różnych rekordach. Sprawdź pole, nie tylko typ albo nazwę.

## Rozwiązany przykład

W fikcyjnym indeksie karta szkoleniowa dotyczy **Urządzenia A**. Informacje do dokumentu dodały **Osoba B** i **Organizacja C**. A jest podmiotem, B i C są autorami. Gdy wyszukujesz materiały *o* Urządzeniu A, filtr po autorach ich nie zastąpi. Pojawienie się B na liście autorów nie oznacza, że karta dotyczy B.

## Zadanie

| Fikcyjny rekord | subject | author |
|---|---|---|
| X | Grupa W | Osoba K, urządzenie testowe U |
| Y | brak wpisu | Osoba K |
| Z | Urządzenie U | brak wpisu |

1. Co w tych polach wskazuje, że X dotyczy grupy? Czy zapis wskazuje konkretnych członków grupy?
2. Czy na podstawie samego pola author można uzupełnić subject w Y?
3. Który rekord znajdziesz po filtrze „dotyczy Urządzenia U”, a który po „U jako autor”? Załóż wyszukiwanie tylko po odpowiednim jawnym polu.

## Odpowiedź i uzasadnienie

1. **Subject wskazuje Grupę W.** W tym wyciągu nie ma danych o jej członkach; nie twórz na jego podstawie wpisów dla osób.
2. **Nie.** K dodał informacje, ale nie wiadomo, kogo lub czego dotyczy dokument. Opisz podmiot jako niepodany.
3. **Z** dotyczy U, a **X** ma U wśród autorów. Brak autora w Z nie zmienia podmiotu ani nie pozwala dopisać autora.

To fikcyjne wyciągi pól, nie kompletne zasoby FHIR ani dane rzeczywistych osób. W projekcie dokumentacji używaj jawnych nazw kolumn „Dotyczy” i „Autorzy”, żeby ułatwić przegląd. Źródło: [HL7 FHIR R5: DocumentReference.subject](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.subject) i [DocumentReference.author](https://hl7.org/fhir/R5/documentreference-definitions.html#DocumentReference.author).
